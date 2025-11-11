<<<<<<< HEAD
"""
VoidCodes Self-Healing Network Defender (v2.0)
------------------------------------------------
Module: detector.py
Purpose: AI-powered anomaly detection using statistical and ML heuristics.
Author: VoidCodes-ux
"""

import os
import sqlite3
import datetime
import statistics
import numpy as np
from sklearn.ensemble import IsolationForest
from joblib import dump, load

class AnomalyDetector:
    def __init__(self, db_path="database/network.db", model_path="models/anomaly_model.joblib"):
        self.db_path = db_path
        self.model_path = model_path
        self.model = None
        self.threshold = 0.15  # base sensitivity (lower = stricter)
        os.makedirs(os.path.dirname(model_path), exist_ok=True)
        os.makedirs(os.path.dirname(db_path), exist_ok=True)

        # Initialize or load database
        self.initialize_database()

        # Try to load existing model
        if os.path.exists(self.model_path):
            try:
                self.model = load(self.model_path)
                print("[INFO] Loaded existing anomaly model.")
            except Exception as e:
                print(f"[WARN] Could not load model: {e}. Retraining fresh.")
                self.train_new_model()
        else:
            print("[INFO] Training new anomaly model...")
            self.train_new_model()

    def initialize_database(self):
        """Ensure alerts database exists."""
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                src TEXT,
                dst TEXT,
                proto INTEGER,
                size INTEGER,
                anomaly_score REAL,
                label TEXT
            )
        """)
        conn.commit()
        conn.close()

    def extract_features(self, log_path="logs/network_log.txt"):
        """Parse logs and extract numeric features for the model."""
        features = []
        try:
            if not os.path.exists(log_path):
                return []

            with open(log_path, "r") as f:
                lines = f.readlines()

            for line in lines[-200:]:  # last 200 entries
                parts = line.strip().split()
                try:
                    size = int(parts[-1].split("=")[-1])
                    proto = int(parts[-2].split("=")[-1])
                    features.append([proto, size])
                except Exception:
                    continue

            return np.array(features)
        except Exception as e:
            print(f"[WARN] Failed to extract features: {e}")
            return []

    def train_new_model(self):
        """Train a new IsolationForest model on 'normal' data."""
        data = self.extract_features()
        if len(data) < 10:
            data = np.random.normal(size=(50, 2))  # synthetic baseline
        self.model = IsolationForest(contamination=self.threshold, random_state=42)
        self.model.fit(data)
        dump(self.model, self.model_path)
        print("[INFO] Trained new baseline anomaly model.")

    def detect_anomalies(self, log_path="logs/network_log.txt"):
        """Run detection and store anomalies to DB."""
        data = self.extract_features(log_path)
        if len(data) == 0:
            return []

        try:
            preds = self.model.predict(data)
            scores = self.model.decision_function(data)
            anomalies = []

            for i, score in enumerate(scores):
                if preds[i] == -1:  # anomaly
                    entry = {
                        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "proto": int(data[i][0]),
                        "size": int(data[i][1]),
                        "anomaly_score": round(abs(score), 4),
                        "label": "Suspicious"
                    }
                    anomalies.append(entry)
                    self.store_alert(entry)

            if anomalies:
                print(f"[ALERT] {len(anomalies)} anomaly(s) detected.")
            return anomalies
        except Exception as e:
            print(f"[ERROR] Detection error: {e}")
            return []

    def store_alert(self, entry):
        """Log detected anomalies into SQLite DB."""
        try:
            conn = sqlite3.connect(self.db_path)
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO alerts (timestamp, src, dst, proto, size, anomaly_score, label)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                entry.get("timestamp"),
                entry.get("src", "Unknown"),
                entry.get("dst", "Unknown"),
                entry.get("proto"),
                entry.get("size"),
                entry.get("anomaly_score"),
                entry.get("label")
            ))
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"[ERROR] Failed to save alert: {e}")

if __name__ == "__main__":
    detector = AnomalyDetector()
    anomalies = detector.detect_anomalies()
    if anomalies:
        print("[DEBUG] Sample Anomalies:", anomalies[:3])
    else:
        print("[INFO] No anomalies detected.")
=======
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
>>>>>>> 3e1c84596ae7d2da34fc481ebf47215246bb072c
