"""
<<<<<<< HEAD
VoidCodes Self-Healing Network Defender (v2.0)
------------------------------------------------
Module: main.py
Purpose: Central orchestrator for Monitor, Detector, and Healer systems.
Author: VoidCodes-ux
"""

import os
import time
import threading
import datetime
from src.monitor import NetworkMonitor
from src.detector import AnomalyDetector
from src.healer import SelfHealer

class DefenderCore:
    def __init__(self):
        self.monitor = None
        self.detector = None
        self.healer = None
        self.running = False
        self.threads = []

    def log(self, message):
        """Print and timestamp system log."""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[MAIN] {timestamp} | {message}")

    def start_system(self):
        """Launch monitor, detector, and healer."""
        if self.running:
            self.log("System already active.")
            return

        self.log("Self-Healing Network Defender starting...")
        self.running = True

        # 1️⃣ Start network monitor
        self.monitor = NetworkMonitor()
        monitor_thread = threading.Thread(target=self.monitor.start_sniffing, daemon=True)
        monitor_thread.start()
        self.threads.append(monitor_thread)
        self.log("Monitor thread started.")

        # 2️⃣ Start anomaly detector loop
        self.detector = AnomalyDetector()
        detector_thread = threading.Thread(target=self.run_detector_loop, daemon=True)
        detector_thread.start()
        self.threads.append(detector_thread)
        self.log("Detector thread started.")

        # 3️⃣ Start healer loop
        self.healer = SelfHealer()
        healer_thread = threading.Thread(target=self.healer.start, daemon=True)
        healer_thread.start()
        self.threads.append(healer_thread)
        self.log("Healer thread started.")

    def run_detector_loop(self):
        """Continuous anomaly detection loop."""
        while self.running:
            anomalies = self.detector.detect_anomalies()
            if anomalies:
                self.log(f"Detected {len(anomalies)} anomalies → Healing triggered.")
                # Optional: integrate automatic healing here if needed
            time.sleep(10)

    def stop_system(self):
        """Gracefully stop all threads."""
        if not self.running:
            self.log("System not running.")
            return

        self.log("Shutting down all defender components...")
        self.running = False

        # Stop monitor
        if self.monitor:
            self.monitor.stop()

        # Stop healer
        if self.healer:
            self.healer.stop()

        self.log("All components stopped.")
        time.sleep(1)

if __name__ == "__main__":
    defender = DefenderCore()
    try:
        defender.start_system()
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        defender.stop_system()
=======
main.py — Orchestrator for Self-Healing Network Defender
Author: VoidCodes-ux
Version: 1.0
"""

import sys, os, time, threading, queue
from datetime import datetime

# Add project root to import path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src import monitor, detector, healer

log_queue = queue.Queue()
running = True
threads = []


def log(msg, level="INFO"):
    """Send log messages to console and GUI queue (if active)."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{level}] {timestamp} | {msg}"
    print(line)
    try:
        log_queue.put(line)
    except Exception:
        pass


def monitor_thread():
    try:
        log("Monitor thread started.")
        monitor.start_monitor()
    except Exception as e:
        log(f"Monitor error: {e}", "ERROR")


def detector_thread():
    try:
        log("Detector thread started.")
        if hasattr(detector, "run_detection"):
            detector.run_detection()
        elif hasattr(detector, "start_detection"):
            detector.start_detection()
        else:
            __import__("src.detector")
    except Exception as e:
        log(f"Detector error: {e}", "ERROR")


def healer_thread():
    try:
        log("Healer thread started.")
        if hasattr(healer, "auto_heal"):
            healer.auto_heal()
        elif hasattr(healer, "start_healer"):
            healer.start_healer()
        else:
            __import__("src.healer")
    except Exception as e:
        log(f"Healer error: {e}", "ERROR")


def run():
    """Run all modules concurrently."""
    global running
    log("Self-Healing Network Defender starting...", "MAIN")

    threads.extend([
        threading.Thread(target=monitor_thread, daemon=True),
        threading.Thread(target=detector_thread, daemon=True),
        threading.Thread(target=healer_thread, daemon=True),
    ])

    for t in threads:
        t.start()

    try:
        while running:
            time.sleep(1)
    except KeyboardInterrupt:
        stop()


def stop():
    """Stop all threads gracefully."""
    global running
    running = False
    log("Shutting down all defender components...", "MAIN")


if __name__ == "__main__":
    log("Running in console mode. GUI not detected.", "INFO")
    run()
>>>>>>> 3e1c84596ae7d2da34fc481ebf47215246bb072c
