"""
Self-Healing Network Defender – Integrated Launcher
Runs Monitor, Detector, Healer, and Flask Dashboard together.
"""

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


import threading
import time
import os
import webbrowser
from src import monitor as monitor_mod
from src import detector as detector_mod
from src import healer as healer_mod

# --- Web Dashboard Import ---
import subprocess
from pathlib import Path

def start_flask():
    """Start Flask dashboard in a background process."""
    web_dir = Path(__file__).resolve().parent.parent / "web"
    subprocess.Popen(
        ["python3", "app.py"],
        cwd=web_dir,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    # wait a moment, then open browser
    time.sleep(2)
    webbrowser.open("http://127.0.0.1:5000")

def run_monitor():
    try:
        monitor_mod.start_monitor()
    except Exception as e:
        print("[MAIN] Monitor error:", e)

def run_detector_loop(interval=30):
    while True:
        try:
            detector_mod.run_detector()
        except Exception as e:
            print("[MAIN] Detector error:", e)
        time.sleep(interval)

def run_healer():
    try:
        healer_mod.run_healer()
    except Exception as e:
        print("[MAIN] Healer error:", e)

if __name__ == "__main__":
    print("[MAIN] 🚀 Launching Self-Healing Network Defender ...")

    # threads for core modules
    t_monitor = threading.Thread(target=run_monitor, daemon=True)
    t_detector = threading.Thread(target=run_detector_loop, daemon=True)
    t_healer = threading.Thread(target=run_healer, daemon=True)

    t_monitor.start()
    t_detector.start()
    t_healer.start()

    # launch Flask dashboard
    start_flask()

    print("[MAIN] All systems active. Flask dashboard is live at http://127.0.0.1:5000")
    print("[MAIN] Press Ctrl+C to exit.")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n[MAIN] Shutting down gracefully.")
