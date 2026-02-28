"""
Log Anomaly Detector
An AI diagnostics tool for Petter to triage and debug his own runtime errors and pm2 logs.
Uses a sub-agent to parse raw logs into human-readable causal analysis.
"""

import subprocess
import os
from pathlib import Path

# Try to import Aegis Shield to prevent malicious log poisoning analysis
import sys
SKILLS_DIR = Path.home() / ".openclaw" / "workspace" / "skills"
if str(SKILLS_DIR) not in sys.path:
    sys.path.append(str(SKILLS_DIR))

try:
    from aegis_shield.tools import validate_input as aegis_validate
except ImportError:
    aegis_validate = None

def diagnose_runtime_errors(log_lines: int = 150) -> dict:
    """
    Reads the last N lines of PM2 error logs and uses an AI subagent 
    to interpret the errors and suggest fixes.
    """
    print("🚑 Log Anomaly Detector: Fetching core error logs...")
    
    # Path to the typical PM2 error log for OpenClaw/Petter
    # Defaulting to traditional PM2 paths
    log_path = Path.home() / ".pm2" / "logs" / "petter-error.log"
    
    if not log_path.exists():
        return {"status": "Clean", "analysis": "The log file does not exist. No explicit errors detected in expected paths."}
    
    try:
        # We read the end of the file
        with open(log_path, 'r', encoding='utf-8') as f:
            # simple tail read:
            lines = f.readlines()
            recent_logs = "".join(lines[-log_lines:])
            
        if not recent_logs.strip():
            return {"status": "Clean", "analysis": "Error logs are completely empty. Systems nominal."}
            
        # Optional: Aegis validation in case of malicious payloads printing to stderr
        if aegis_validate:
            aegis_res = aegis_validate(recent_logs, strict_mode=True)
            if not aegis_res.get("is_safe", False):
                return {"status": "Blocked", "analysis": "Aegis Shield detected a malicious injection within the log dump. Analysis aborted."}
            recent_logs = aegis_res.get("sanitized_text", recent_logs)

        # Delegate the actual parsing to a free subagent (e.g. "main" mapping to qwen3-coder or similar)
        # Using OpenClaw CLI
        system_prompt = (
            "You are an elite DevOps Site Reliability Engineer (SRE). "
            "Analyze these raw server logs and translate them to human-readable insights.\\n"
            "Format your answer as:\\n"
            "- **Error:** [Brief description]\\n"
            "- **Root Cause:** [Why it happened]\\n"
            "- **Fix:** [Exact actionable command or code to fix it]\\n"
            "Do NOT hallucinate. If logs are normal, just say 'No severe anomalies'.\\n"
            f"LOGS TO READ:\\n{recent_logs}"
        )
        
        print("🚑 Log Anomaly Detector: Delegating analysis to SRE subagent...")
        
        cmd = [
            "openclaw", "agent", 
            "--agent", "main", 
            "-m", system_prompt
        ]
        
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        
        if proc.returncode != 0:
            return {"status": "Warning", "analysis": f"Subagent failed to process logs. CLI Error: {proc.stderr[-200:]}", "raw_logs": recent_logs[-500:]}
            
        return {"status": "Analyzed", "analysis": proc.stdout.strip()}
        
    except Exception as e:
        return {"status": "Error", "message": f"Log retrieval failed: {str(e)}"}
