"""
Self-Healing Network Defender – Live Dashboard
Adds Chart.js analytics + WebSocket live updates
"""

from flask import Flask, render_template
from flask_socketio import SocketIO
import sqlite3, os, time, threading

app = Flask(__name__, template_folder="templates", static_folder="static")
socketio = SocketIO(app, cors_allowed_origins="*")

DB_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "../database/network.db"))

def fetch_data(table, limit=50):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM {table} ORDER BY id DESC LIMIT ?", (limit,))
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows

@app.route("/")
def dashboard():
    alerts = fetch_data("alerts", 50)
    heals  = fetch_data("heal_actions", 50)
    return render_template("dashboard.html", alerts=alerts, heals=heals)

def stream_updates():
    """Emit alerts/heals counts every few seconds."""
    while True:
        try:
            conn = sqlite3.connect(DB_PATH)
            cur = conn.cursor()
            cur.execute("SELECT COUNT(*) FROM alerts")
            alerts_count = cur.fetchone()[0]
            cur.execute("SELECT COUNT(*) FROM heal_actions")
            heals_count = cur.fetchone()[0]
            conn.close()
            socketio.emit("update_counts",
                          {"alerts": alerts_count, "heals": heals_count})
        except Exception as e:
            print("[ERROR] stream_updates:", e)
        time.sleep(5)

if __name__ == "__main__":
    threading.Thread(target=stream_updates, daemon=True).start()
    socketio.run(app, host="0.0.0.0", port=5000)
