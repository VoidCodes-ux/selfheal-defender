"""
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
