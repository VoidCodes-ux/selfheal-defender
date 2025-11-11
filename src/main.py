"""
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
