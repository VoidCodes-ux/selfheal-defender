# 🛡️ Self-Healing Network Defender

**Author:** [VoidCodes-ux](https://github.com/VoidCodes-ux)  
**Version:** Final GUI Build (v2.0)

An adaptive self-healing cybersecurity tool built in **Python 3**, using:
- **Scapy** for packet capture  
- **Tkinter GUI** for live monitoring  
- **SQLite3** for anomaly logging  
- **Healer Engine** for automated recovery  
- Fully portable `.exe` for USB deployment  

---

## 🚀 Features
- Live traffic capture & log feed  
- Machine-learning-based anomaly detection  
- Self-healing network recovery (firewall, DNS, adapter reset)  
- GUI dashboard (no browser required)  
- Works from USB on any Windows device  

---

## 🧰 Run (Development)
```powershell
.\.venv\Scripts\Activate.ps1
python -m src.gui


---

## ?? Project Structure

\\\
selfheal-defender/
+-- src/
�   +-- monitor.py
�   +-- detector.py
�   +-- healer.py
�   +-- main.py
�   +-- start_defender.pyw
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
