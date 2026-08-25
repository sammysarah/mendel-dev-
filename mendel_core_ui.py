from flask import Flask, redirect
import sqlite3, os, psutil, time

app = Flask(__name__)
DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"
START_TIME = time.time()

@app.route("/")
def index():
    db = sqlite3.connect(DB_PATH) if os.path.exists(DB_PATH) else None
    tasks = []
    if db:
        try:
            tasks = db.cursor().execute("SELECT id, agent_id, action, status FROM tasks ORDER BY id DESC LIMIT 15").fetchall()
        except Exception:
            tasks = []
        db.close()
    
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent
    uptime = int(time.time() - START_TIME)
    
    rows = ""
    for t in tasks:
        color = "#00ff66" if t[3] == "completed" else "#ffaa00" if t[3] == "pending" else "#ff3333"
        rows += f"<tr><td>#{t[0]}</td><td><b>{t[1]}</b></td><td>{t[2]}</td><td><span style='color:{color};'>{t[3].upper()}</span></td></tr>"
    if not rows:
        rows = "<tr><td colspan='4' style='text-align:center;color:#666;'>Keine Tasks vorhanden</td></tr>"

    return f"""
    <html>
    <head>
        <title>Mendel Enterprise</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <meta http-equiv="refresh" content="3">
        <style>
            body {{ background: #0a0c10; color: #c9d1d9; font-family: monospace; padding: 15px; margin: 0; }}
            h2 {{ color: #58a6ff; border-bottom: 1px solid #21262d; padding-bottom: 10px; }}
            .card {{ background: #12161f; border: 1px solid #21262d; padding: 12px; margin-bottom: 15px; border-radius: 6px; }}
            .btn {{ background: #21262d; color: #c9d1d9; border: 1px solid #30363d; padding: 8px 14px; text-decoration: none; font-weight: bold; border-radius: 6px; display: inline-block; margin-right: 10px; }}
            table {{ width: 100%; border-collapse: collapse; background: #12161f; margin-top: 15px; border: 1px solid #21262d; }}
            th, td {{ padding: 10px; border-bottom: 1px solid #21262d; text-align: left; font-size: 12px; }}
            th {{ background: #161b22; color: #8b949e; }}
        </style>
    </head>
    <body>
        <h2>MENDEL // ENTERPRISE CONTROL CENTER</h2>
        <div class="card">
            <b>System-Status:</b> Online<br>
            CPU-Last: {cpu}% | RAM-Nutzung: {ram}% | Uptime: {uptime}s
        </div>
        <div>
            <a class="btn" href="/scan">⚡ Scan Triggern</a>
            <a class="btn" href="/clear" style="border-color:#670606; color:#ff7b72;">🗑️ Queue Bereinigen</a>
        </div>
        <table>
            <tr><th>ID</th><th>Agent</th><th>Aktion</th><th>Status</th></tr>
            {rows}
        </table>
    </body>
    </html>
    """

@app.route("/scan")
def scan():
    if os.path.exists(DB_PATH):
        db = sqlite3.connect(DB_PATH)
        db.cursor().execute("INSERT INTO tasks (agent_id, action, status) VALUES ('enterprise_agent', 'goldgraeber_scan', 'pending')")
        db.commit()
        db.close()
    return redirect("/")

@app.route("/clear")
def clear():
    if os.path.exists(DB_PATH):
        db = sqlite3.connect(DB_PATH)
        db.cursor().execute("DELETE FROM tasks WHERE status != 'running'")
        db.commit()
        db.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8051)
