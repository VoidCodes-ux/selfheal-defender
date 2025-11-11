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
