import os, time, datetime, yaml
from scapy.all import sniff, IP

# Auto-create log and database folders
os.makedirs("logs", exist_ok=True)
os.makedirs("database", exist_ok=True)
os.makedirs("config", exist_ok=True)

def load_config():
    config_path = os.path.join(os.path.dirname(__file__), "../config/settings.yaml")
    if not os.path.exists(config_path):
        # Default config for fresh USB runs
        default = {
            "network_interface": "Wi-Fi",
            "log_file": "logs/network_log.txt",
            "database_path": "database/network.db",
            "packet_limit": 100
        }
        with open(config_path, "w") as f:
            yaml.dump(default, f)
        return default
    with open(config_path, "r") as f:
        return yaml.safe_load(f)

def run_capture(gui_log=None):
    cfg = load_config()
    log_file = cfg.get("log_file", "logs/network_log.txt")
    interface = cfg.get("network_interface", "Wi-Fi")

    def log(msg):
        if gui_log: gui_log(msg)
        else: print(msg)

    log(f"[+] Starting monitor on: {interface}")
    log_file_path = os.path.abspath(log_file)

    try:
        # Define packet handler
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
