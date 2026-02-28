---
name: Log-Anomaly-Detector
display_name: Log Diagnostics SRE
version: 1.0.0
author: The AI Hive-Mind & Maxi
category: devops
tags: ["logs", "debugging", "sre", "pm2", "error", "monitoring"]
description: |
  Log Anomaly Detector allows Petter to diagnose his own runtime and pm2 crashes.
  It reads `petter-error.log`, protects against poison injections via Aegis Shield,
  and delegates root-cause analysis to a free LLM backend (acting as an SRE).
requires_venv: scientific_venv
---

# SKILL: Log-Anomaly-Detector

**The AI Physician for the AI.**

When Petter crashes or users report errors, he no longer needs to blindly guess. 
He uses this skill to read his own operational logs and outputs a neat summary pinpointing the Root Cause and Actionable Fix.

## Tool Schema
```json
{
  "tools": [
    {
      "name": "diagnose_runtime_errors",
      "description": "Read and decipher server/pm2 error logs to quickly find out why a system crashed or API failed.",
      "parameters": {
        "type": "object",
        "properties": {
          "log_lines": { "type": "number", "default": 150, "description": "Number of recent error lines to sample from the pm2 logs." }
        },
        "required": []
      }
    }
  ]
}
```
