"""
Self-Healing Network Defender – Healer Engine
---------------------------------------------
Monitors the alerts table and automatically performs
self-healing actions such as IP blocking and network restart.
"""

import os, sqlite3, datetime, subprocess, time

DB_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "../database/network.db"))
ACTIONS_LOG = os.path.abspath(os.path.join(os.path.dirname(__file__), "../logs/heal_actions.log"))

os.makedirs(os.path.dirname(ACTIONS_LOG), exist_ok=True)

# -------------------------------------------------------------
#  Helper utilities
# -------------------------------------------------------------
def log_action(msg):
    """Write to both file and console."""
    stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"{stamp} | {msg}"
    print("[HEAL]", line)
    with open(ACTIONS_LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")

def init_db():
    """Ensure heal_actions table exists."""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS heal_actions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT,
                    src_ip TEXT,
                    action TEXT,
                    result TEXT
                )""")
    conn.commit()
    conn.close()

def fetch_new_alerts(last_id):
    """Grab any new alerts since last check."""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT id, timestamp, src_ip, message FROM alerts WHERE id > ? ORDER BY id ASC", (last_id,))
    rows = cur.fetchall()
    conn.close()
    return rows

# -------------------------------------------------------------
#  Healing logic
# -------------------------------------------------------------
def block_ip(ip):
    """Block IP via iptables."""
    try:
        cmd = ["sudo", "iptables", "-A", "INPUT", "-s", ip, "-j", "DROP"]
        subprocess.run(cmd, check=True)
        return f"Blocked {ip} successfully"
    except subprocess.CalledProcessError as e:
        return f"Failed to block {ip}: {e}"

def restart_network():
    """
    WSL-safe version:
    WSL doesn't use NetworkManager or systemd, so we just check
    network connectivity with a short ping test instead.
    """
    try:
        # ping Google's DNS once; hide output
        subprocess.run(["ping", "-c", "1", "8.8.8.8"],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return "WSL network check OK (ping successful)"
    except subprocess.CalledProcessError:
        return "WSL network check failed (ping unreachable)"


def perform_heal(src_ip, message):
    """Decide which action to take."""
    if "High outbound" in message or "Too many packets" in message:
        result = block_ip(src_ip)
    elif "ML anomaly" in message:
        result = restart_network()
    else:
        result = "Logged only (no critical action)"
    log_action(f"{src_ip} | {message} -> {result}")

    # record in DB
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("INSERT INTO heal_actions (timestamp, src_ip, action, result) VALUES (?, ?, ?, ?)",
                (str(datetime.datetime.now()), src_ip, message, result))
    conn.commit()
    conn.close()

# -------------------------------------------------------------
#  Main loop
# -------------------------------------------------------------
def run_healer(poll_interval=10):
    print("[+] Self-Healing Engine active.")
    init_db()
    last_id = 0
    while True:
        new_alerts = fetch_new_alerts(last_id)
        if new_alerts:
            for aid, ts, ip, msg in new_alerts:
                perform_heal(ip, msg)
                last_id = aid
        time.sleep(poll_interval)

if __name__ == "__main__":
    try:
        run_healer()
    except KeyboardInterrupt:
        print("\n[!] Healer stopped by user.")
