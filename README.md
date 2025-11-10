# ??? Self-Healing Network Defender

**Author:** [VoidCodes-ux](https://github.com/VoidCodes-ux)  
**Version:** 1.0  
**Platform:** Windows 11 / WSL Ubuntu / Portable USB  
**Language:** Python 3.10+

---

## ?? Overview
The **Self-Healing Network Defender** is an AI-powered Intrusion Detection and Self-Recovery System.  
It monitors network activity, detects anomalies, and automatically repairs or isolates affected systems.

---

## ?? Key Components

| Module | Function |
|--------|-----------|
| monitor.py | Captures live packets using Scapy |
| detector.py | Analyzes behavior for anomalies |
| healer.py | Executes self-repair and recovery actions |
| web/app.py | Real-time dashboard (coming soon) |
| start_defender.pyw | Launch entry point for .exe build |

---

## ?? Development Update (November 2025)
> The **Flask web dashboard** is temporarily disabled in the .exe version.  
> Currently, all real-time alerts and healing actions are visible directly in the **Ubuntu or PowerShell console**.  
> The next update will re-enable the live browser dashboard with SocketIO charts.

---

## ?? Project Structure

\\\
selfheal-defender/
+-- src/
¦   +-- monitor.py
¦   +-- detector.py
¦   +-- healer.py
¦   +-- main.py
¦   +-- start_defender.pyw
¦
+-- web/
¦   +-- app.py
¦   +-- templates/dashboard.html
¦   +-- static/css/style.css
¦
+-- config/settings.yaml
+-- database/network.db
+-- logs/network_log.txt
+-- requirements.txt
+-- Dockerfile
+-- LICENSE.txt
+-- README.md
\\\

---

## ?? Run From Source

\\\powershell
.\.venv\Scripts\Activate.ps1
python -m src.main
\\\

Live events and healing logs will print to the terminal.

---

## ?? Build as .EXE

\\\powershell
pyinstaller --onefile --noconsole src\start_defender.pyw --name SelfHeal-Defender
\\\

Result:
\\\
dist\SelfHeal-Defender.exe
\\\

---

## ?? USB Deployment

Copy to your USB (D:\):

\\\
D:\
+-- SelfHeal-Defender.exe
+-- README.txt
+-- LICENSE.txt
+-- logs\
\\\

Double-click the .exe ? runs defense and healing logic  
?? Browser dashboard feature coming soon.

---

## ?? License

Licensed under the MIT License (see LICENSE.txt)

---

**VoidCodes-ux**  
Cybersecurity & Offensive Security Enthusiast  
[GitHub ?](https://github.com/VoidCodes-ux)
