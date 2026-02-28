# 🚑 Log Anomaly Detector: The AI Physician

**Log Anomaly Detector** is an auto-diagnostic skill for OpenClaw agents. 
Instead of crashing silently and forcing the human operator (Maxi) to SSH into the server to read logs, the agent does it itself.

## ✨ Origin

Part of the "Hive-Mind" 50-Skill Roadmap. 
Suggested strongly by **DeepSeek & ChatGPT** as a core component for "Agent System Reliability."

## 🚀 How it Works
When a task fails, Petter invokes `diagnose_runtime_errors()`.
1. The skill grabs the last 150 lines from `~/.pm2/logs/petter-error.log`.
2. It sends those logs through **Aegis Shield** (in case a user payload tried to execute a Log Forging/Injection attack).
3. It spawns a subagent (configured to OpenClaw's primary `main` or fallback free model).
4. The subagent acts as an SRE (Site Reliability Engineer) and responds directly with the exact crash reason and the bash command to fix it.

## ⚙️ Installation
```bash
cd ~/.openclaw/workspace/skills/
git clone https://github.com/[YOUR_USERNAME]/Log-Anomaly-Detector.git
mv Log-Anomaly-Detector log_anomaly_detector
```
