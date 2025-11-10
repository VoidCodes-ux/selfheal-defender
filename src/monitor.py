"""
Self-Healing Network Defender – Network Monitor
Windows 11 / Scapy-Npcap compatible version
---------------------------------------------
Captures packets from the chosen adapter, logs to file and SQLite.
Includes debug prints and safe timeouts.
"""

import os, datetime, sqlite3, psutil, yaml, sys
from scapy.all import sniff, IP, TCP, UDP, conf

# --- Load configuration ---
CONFIG_PATH = os.path.join(os.path.dirname(__file__), "../config/settings.yaml")
print(f"[DEBUG] Loading configuration from {CONFIG_PATH}")

try:
    with open(CONFIG_PATH, "r") as f:
        config = yaml.safe_load(f)
except Exception as e:
    print(f"[ERROR] Cannot read config: {e}")
    sys.exit(1)

INTERFACE = config.get("network_interface")
LOG_FILE = os.path.abspath(os.path.join(os.path.dirname(__file__), "../", config.get("log_file", "logs/network_log.txt")))
DB_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "../", config.get("database_path", "database/network.db")))
PACKET_LIMIT = config.get("packet_limit", 100)

# --- Prepare folders ---
for path in (os.path.dirname(LOG_FILE), os.path.dirname(DB_PATH)):
    os.makedirs(path, exist_ok=True)

print(f"[DEBUG] Interface: {INTERFACE}")
print(f"[DEBUG] Log file: {LOG_FILE}")
print(f"[DEBUG] Database: {DB_PATH}")

# --- Initialize database ---
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS network_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            src_ip TEXT,
            dst_ip TEXT,
            protocol TEXT,
            bytes_sent INTEGER,
            bytes_recv INTEGER
        )
    """)
    conn.commit()
    conn.close()

# --- Logging helper ---
def log_event(data: str):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{datetime.datetime.now()} | {data}\n")

# --- Packet handler ---
def process_packet(pkt):
    if IP in pkt:
        src, dst = pkt[IP].src, pkt[IP].dst
        proto = "TCP" if TCP in pkt else "UDP" if UDP in pkt else "Other"
        io = psutil.net_io_counters()
        event = f"{src} -> {dst} | {proto} | Sent:{io.bytes_sent} Recv:{io.bytes_recv}"
        log_event(event)
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                "INSERT INTO network_events (timestamp, src_ip, dst_ip, protocol, bytes_sent, bytes_recv) VALUES (?, ?, ?, ?, ?, ?)",
                (str(datetime.datetime.now()), src, dst, proto, io.bytes_sent, io.bytes_recv),
            )
            conn.commit()
        print("[PKT]", src, "->", dst, proto)  # real-time feedback

# --- Start monitor ---
def start_monitor():
    print(f"[+] Starting monitor on: {INTERFACE}")
    print("[+] This will run for 20 seconds...")
    init_db()
    try:
        sniff(
            iface=INTERFACE,
            prn=process_packet,
            timeout=20,   # stops automatically
            store=False
        )
    except PermissionError:
        print("[ERROR] Permission denied. Run as Administrator.")
    except OSError as e:
        print(f"[ERROR] Cannot open adapter: {e}")
    except KeyboardInterrupt:
        print("\n[!] Capture interrupted by user.")
    finally:
        print("[+] Capture complete.")
        if os.path.exists(LOG_FILE):
            print(f"[+] Log saved to: {LOG_FILE}")
        else:
            print("[WARN] No log file created.")

if __name__ == "__main__":
    start_monitor()
