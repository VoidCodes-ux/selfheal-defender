"""
Self-Healing Network Defender – Anomaly Detector
------------------------------------------------
Analyzes network traffic logs for suspicious behavior
and reports anomalies to the console + database.
"""

import os, sqlite3, datetime, statistics, joblib
from sklearn.ensemble import IsolationForest

DB_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "../database/network.db"))
MODEL_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "../models/anomaly_model.pkl"))

os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)

# --- Utility: Fetch recent events from database ---
def fetch_recent_events(limit=200):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT id, timestamp, src_ip, dst_ip, protocol, bytes_sent, bytes_recv FROM network_events ORDER BY id DESC LIMIT ?", (limit,))
    rows = cur.fetchall()
    conn.close()
    return rows

# --- Simple rule-based detector ---
def rule_based_detection(events):
    alerts = []
    src_counter = {}
    for _, ts, src, dst, proto, sent, recv in events:
        src_counter[src] = src_counter.get(src, 0) + 1
        if int(sent) > 10_000_000:
            alerts.append((ts, src, f"High outbound traffic: {sent} bytes"))
        if proto not in ("TCP", "UDP"):
            alerts.append((ts, src, f"Unknown protocol: {proto}"))
    for src, count in src_counter.items():
        if count > 50:
            alerts.append((datetime.datetime.now(), src, f"Too many packets ({count}) in short period"))
    return alerts

# --- Optional ML-based detection (using bytes_sent / bytes_recv) ---
def train_or_load_model(events):
    import numpy as np
    data = [(int(e[5]), int(e[6])) for e in events if e[5] and e[6]]
    if len(data) < 20:
        print("[INFO] Not enough data for ML training; using rule-based only.")
        return None
    X = np.array(data)
    if os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
    else:
        print("[INFO] Training new IsolationForest model...")
        model = IsolationForest(contamination=0.05, random_state=42)
        model.fit(X)
        joblib.dump(model, MODEL_PATH)
    return model

def ml_based_detection(model, events):
    import numpy as np
    alerts = []
    if not model:
        return alerts
    X = np.array([(int(e[5]), int(e[6])) for e in events])
    preds = model.predict(X)
    for event, pred in zip(events, preds):
        if pred == -1:  # anomaly
            ts, src, dst, proto = event[1], event[2], event[3], event[4]
            alerts.append((ts, src, f"ML anomaly detected on {proto} traffic to {dst}"))
    return alerts

# --- Log alerts back into database ---
def log_alerts(alerts):
    if not alerts:
        print("[+] No anomalies detected.")
        return
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS alerts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT,
                    src_ip TEXT,
                    message TEXT)""")
    for ts, src, msg in alerts:
        cur.execute("INSERT INTO alerts (timestamp, src_ip, message) VALUES (?, ?, ?)", (str(ts), src, msg))
        print(f"[ALERT] {ts} | {src} | {msg}")
    conn.commit()
    conn.close()

# --- Main run ---
def run_detector():
    print("[+] Loading recent network events...")
    events = fetch_recent_events()
    if not events:
        print("[WARN] No events in database yet. Run monitor first.")
        return

    rule_alerts = rule_based_detection(events)
    model = train_or_load_model(events)
    ml_alerts = ml_based_detection(model, events)

    all_alerts = rule_alerts + ml_alerts
    log_alerts(all_alerts)

if __name__ == "__main__":
    run_detector()
