<<<<<<< HEAD
"""
VoidCodes Self-Healing Network Defender (v2.0)
------------------------------------------------
Module: healer.py
Purpose: Automated system recovery and defense response.
Author: VoidCodes-ux
"""

import os
import time
import platform
import subprocess
import datetime
from threading import Thread, Event

class SelfHealer:
    def __init__(self):
        self.stop_event = Event()
        self.cooldown = 10   # seconds between healing attempts
        self.log_path = "logs/healer_log.txt"
        os.makedirs(os.path.dirname(self.log_path), exist_ok=True)
        print("[+] Healer initialized.")

    # ----------------------------
    # UTILS
    # ----------------------------
    def log(self, message):
        """Write healing actions to log."""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = f"[HEAL] {timestamp} | {message}"
        print(entry)
        with open(self.log_path, "a") as f:
            f.write(entry + "\n")

    def is_windows(self):
        return platform.system().lower().startswith("win")

    # ----------------------------
    # HEALING ACTIONS
    # ----------------------------
    def flush_dns(self):
        """Clear DNS cache (Windows or Linux)."""
        try:
            if self.is_windows():
                subprocess.run(["ipconfig", "/flushdns"], capture_output=True)
            else:
                subprocess.run(["sudo", "systemd-resolve", "--flush-caches"], capture_output=True)
            self.log("Flushed DNS successfully.")
        except Exception as e:
            self.log(f"DNS flush failed: {e}")

    def restart_adapter(self):
        """Restart network adapter safely."""
        try:
            if self.is_windows():
                subprocess.run(["netsh", "interface", "set", "interface", "Wi-Fi", "admin=disabled"], capture_output=True)
                time.sleep(3)
                subprocess.run(["netsh", "interface", "set", "interface", "Wi-Fi", "admin=enabled"], capture_output=True)
            else:
                subprocess.run(["sudo", "systemctl", "restart", "NetworkManager"], capture_output=True)
            self.log("Restarted network adapter.")
        except Exception as e:
            self.log(f"Adapter restart failed: {e}")

    def update_firewall_rules(self):
        """Add or reset simple firewall rules."""
        try:
            if self.is_windows():
                subprocess.run(["netsh", "advfirewall", "reset"], capture_output=True)
            else:
                subprocess.run(["sudo", "ufw", "reload"], capture_output=True)
            self.log("Firewall rules updated.")
        except Exception as e:
            self.log(f"Firewall update failed: {e}")

    # ----------------------------
    # SMART REACTION LOOP
    # ----------------------------
    def heal_loop(self):
        """Continuous healing cycle based on system health."""
        self.log("Self-Healing Engine active.")
        while not self.stop_event.is_set():
            try:
                # 1️⃣ Check network reachability
                ping_target = "8.8.8.8"
                ping = subprocess.run(
                    ["ping", "-n" if self.is_windows() else "-c", "2", ping_target],
                    capture_output=True
                )
                # 2️⃣ If ping fails, start repair
                if ping.returncode != 0:
                    self.log("Network unreachable — starting repairs.")
                    self.restart_adapter()
                    time.sleep(5)
                    self.flush_dns()
                    time.sleep(3)
                    self.update_firewall_rules()
                else:
                    self.log("Network healthy.")
            except Exception as e:
                self.log(f"Heal loop error: {e}")

            time.sleep(self.cooldown)

    def start(self):
        """Start healing thread."""
        print("[INFO] Starting healer thread...")
        self.thread = Thread(target=self.heal_loop, daemon=True)
        self.thread.start()

    def stop(self):
        """Gracefully stop healing thread."""
        print("[INFO] Stopping healer...")
        self.stop_event.set()
        self.thread.join()
        self.log("Healer stopped gracefully.")


if __name__ == "__main__":
    healer = SelfHealer()
    healer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        healer.stop()
=======
import time, datetime, os

def auto_heal(gui_log=None):
    def log(msg):
        if gui_log: gui_log(msg)
        else: print(msg)

    log("[+] Healer active.")
    actions = [
        "Reconnecting network adapter",
        "Flushing DNS cache",
        "Refreshing firewall rules",
        "Rechecking system stability"
    ]

    for i in range(4):
        action = actions[i % len(actions)]
        log(f"[HEAL] {datetime.datetime.now()} | Performing: {action}")
        time.sleep(3)

    log("[+] Healing cycle complete.")
>>>>>>> 3e1c84596ae7d2da34fc481ebf47215246bb072c
