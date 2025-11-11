<<<<<<< HEAD
"""
VoidCodes Self-Healing Network Defender (v2.0)
------------------------------------------------
Module: monitor.py
Purpose: Adaptive packet monitoring and network telemetry logger.
Author: VoidCodes-ux
"""

import os
import yaml
import psutil
import datetime
from scapy.all import sniff, IP, conf
from threading import Event

class NetworkMonitor:
    def __init__(self, config_path="config/settings.yaml"):
        self.config_path = config_path
        self.config = self.load_config()
        self.stop_event = Event()

        # Ensure logs folder exists
        os.makedirs(os.path.dirname(self.config['log_file']), exist_ok=True)

        # Detect live interface automatically
        self.interface = self.detect_active_interface()
        print(f"[DEBUG] Active interface: {self.interface}")

    def load_config(self):
        """Load YAML configuration"""
        try:
            with open(self.config_path, 'r') as file:
                return yaml.safe_load(file)
        except Exception as e:
            print(f"[ERROR] Failed to load config: {e}")
            return {
                'network_interface': 'auto',
                'log_file': 'logs/network_log.txt',
                'database_path': 'database/network.db',
                'packet_limit': 100
            }

    def detect_active_interface(self):
        """Auto-detect the most active interface (Wi-Fi, Ethernet, or VPN)"""
        interfaces = psutil.net_if_stats()
        for name, stats in interfaces.items():
            if stats.isup:
                return name
        return self.config.get("network_interface", "Wi-Fi")

    def log_packet(self, packet):
        """Log basic packet info to the log file."""
        try:
            if IP in packet:
                src = packet[IP].src
                dst = packet[IP].dst
                proto = packet[IP].proto
                size = len(packet)
                timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                log_entry = f"[{timestamp}] SRC={src} DST={dst} PROTO={proto} SIZE={size}\n"
                with open(self.config['log_file'], 'a') as f:
                    f.write(log_entry)

        except Exception as e:
            print(f"[WARN] Failed to log packet: {e}")

    def start_sniffing(self):
        """Begin packet capture loop."""
        print("[+] Starting adaptive monitor...")
        print(f"[+] Logging to: {self.config['log_file']}")
        print(f"[+] Listening on interface: {self.interface}")

        try:
            sniff(
                iface=self.interface,
                prn=self.log_packet,
                store=False,
                count=int(self.config.get('packet_limit', 100)),
                stop_filter=lambda p: self.stop_event.is_set()
            )
        except PermissionError:
            print("[ERROR] Permission denied. Run as Administrator or use sudo.")
        except Exception as e:
            print(f"[ERROR] Monitor crashed: {e}")

    def stop(self):
        """Stop packet capture."""
        print("[INFO] Stopping monitor...")
        self.stop_event.set()

if __name__ == "__main__":
    monitor = NetworkMonitor()
    monitor.start_sniffing()
    monitor.stop()
=======
import os, time, datetime, yaml, sys, psutil
from scapy.all import sniff, IP

# Ensure essential folders exist
os.makedirs("logs", exist_ok=True)
os.makedirs("database", exist_ok=True)
os.makedirs("config", exist_ok=True)

def resource_path(relative_path):
    """Return correct path for both source and PyInstaller .exe"""
    try:
        base_path = sys._MEIPASS  # PyInstaller temp dir
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def detect_active_interface():
    """Auto-detect the first active, non-virtual network interface"""
    try:
        for name, stats in psutil.net_if_stats().items():
            if stats.isup and not name.lower().startswith(("loopback", "npcap", "local area", "bluetooth")):
                return name
    except Exception:
        pass
    return "Wi-Fi"  # fallback default

def load_config():
    """Load or create settings.yaml; auto-detect interface if missing"""
    config_path = resource_path("config/settings.yaml")

    if not os.path.exists(config_path):
        iface = detect_active_interface()
        default = {
            "network_interface": iface,
            "log_file": "logs/network_log.txt",
            "database_path": "database/network.db",
            "packet_limit": 100
        }
        with open("config/settings.yaml", "w") as f:
            yaml.dump(default, f)
        return default

    with open(config_path, "r") as f:
        cfg = yaml.safe_load(f)

    # Verify the interface is still valid; auto-correct if not
    iface = cfg.get("network_interface", "Wi-Fi")
    if iface not in psutil.net_if_stats() or not psutil.net_if_stats()[iface].isup:
        cfg["network_interface"] = detect_active_interface()
        with open("config/settings.yaml", "w") as f:
            yaml.dump(cfg, f)

    return cfg

def run_capture(gui_log=None):
    cfg = load_config()
    log_file = cfg.get("log_file", "logs/network_log.txt")
    interface = cfg.get("network_interface", "Wi-Fi")
    log_file_path = os.path.abspath(log_file)

    def log(msg):
        if gui_log:
            gui_log(msg)
        else:
            print(msg)

    log(f"[+] Starting monitor on: {interface}")

    try:
        def packet_callback(packet):
            if IP in packet:
                ip_src = packet[IP].src
                ip_dst = packet[IP].dst
                log_entry = f"{datetime.datetime.now()} | {ip_src} → {ip_dst}\n"
                with open(log_file_path, "a") as f:
                    f.write(log_entry)

        sniff(iface=interface, prn=packet_callback, count=cfg.get("packet_limit", 100))
        log(f"[+] Capture complete. Log saved to {log_file_path}")

    except PermissionError:
        log("[ERROR] Permission denied. Try running as Administrator.")
    except Exception as e:
        log(f"[ERROR] {str(e)}")
>>>>>>> 3e1c84596ae7d2da34fc481ebf47215246bb072c
