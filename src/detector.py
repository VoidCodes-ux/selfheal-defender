import os, sqlite3, datetime, statistics, joblib

os.makedirs("database", exist_ok=True)

def run_detection(gui_log=None):
    def log(msg):
        if gui_log: gui_log(msg)
        else: print(msg)

    log("[+] Running anomaly detector...")

    db_path = "database/network.db"
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    cur.execute("""CREATE TABLE IF NOT EXISTS alerts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        src_ip TEXT,
        dst_ip TEXT,
        protocol TEXT,
        risk_level TEXT
    )""")
    conn.commit()

    # Fake anomaly entries for simulation
    samples = [
        ("8.8.8.8", "192.168.1.5", "ICMP", "LOW"),
        ("185.199.110.154", "192.168.1.5", "TCP", "HIGH")
    ]
    now = datetime.datetime.now()

    for s in samples:
        cur.execute("INSERT INTO alerts (timestamp, src_ip, dst_ip, protocol, risk_level) VALUES (?, ?, ?, ?, ?)",
                    (now, *s))
        log(f"[ALERT] Suspicious traffic: {s[0]} → {s[1]} [{s[3]} risk]")

    conn.commit()
    conn.close()
    log("[+] Detection phase complete.")
