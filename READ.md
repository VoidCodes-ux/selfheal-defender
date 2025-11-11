# 🧠 VoidCodes Self-Healing Network Defender

### A Smart Cyber-Defense Project with a Live Tkinter “Cyber-Eyes” GUI 👁️

This project is a **fully autonomous, self-healing network defender** designed and developed by **VoidCodes-ux**.  
It monitors live network traffic, detects anomalies through lightweight AI logic, and performs automatic recovery
actions — all wrapped in a visually themed Tkinter GUI featuring animated, glowing cyber-eyes.

---

## 🧩 Features
- 🔍 **Real-time network monitoring** (via Scapy)
- 🧠 **AI-assisted anomaly detection** (via scikit-learn & joblib)
- 🧰 **Self-healing automation** (auto-reconnect, flush DNS, reset adapter)
- 💠 **GUI-only mode** (Tkinter, no browser needed)
- 👁️ **Dynamic “VoidCodes” cyber-eye animation**
- 💾 **Offline & USB-ready executable build** (PyInstaller)

---

## 🧠 System Requirements
| Platform | Requirements |
|-----------|---------------|
| **Windows 11/10** | Python 3.12 – 3.14, VS Code + PowerShell 7 |
| **Ubuntu / WSL2** | Python 3.12+, `sudo` access for Scapy |
| **RAM** | ≥ 4 GB recommended |
| **Privileges** | Admin rights required for packet capture / self-heal actions |

---

## ⚙️ Folder Structure
selfheal-defender/
│
├── src/
│ ├── main.py # Orchestrator (threads + logic)
│ ├── monitor.py # Packet capture + logging
│ ├── detector.py # AI anomaly detection
│ ├── healer.py # Self-healing automation
│ └── gui.py # Tkinter cyber-eye interface
│
├── config/
│ └── settings.yaml # Network interface & paths
│
├── logs/ # Live capture logs
├── database/ # SQLite event data
├── models/ # Optional ML models
├── static/ # Assets or icons (optional)
│
├── requirements.txt
├── LICENSE.txt
└── README.md


---

## 🧭 Installation & Setup

### 🪟 Windows / VS Code + PowerShell
```powershell
# 1️⃣  Clone the repo
git clone https://github.com/VoidCodes-ux/selfheal-defender.git
cd selfheal-defender

# 2️⃣  Create and activate environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3️⃣  Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# 4️⃣  Run GUI
python src\gui.py
