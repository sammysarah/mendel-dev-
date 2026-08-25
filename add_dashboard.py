path = "mendel_core_stack.py"
with open(path, "r") as f:
    content = f.read()

if "@app.get(\"/dashboard\")" not in content:
    addition = """
from fastapi.responses import HTMLResponse
import sqlite3

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard():
    conn = sqlite3.connect("/home/sammy/mendel-dev/nexus_queue.db")
    cursor = conn.cursor()
    tasks = cursor.execute("SELECT id, agent_id, status FROM tasks ORDER BY id DESC LIMIT 50").fetchall()
    conn.close()
    
    rows = "".join([f"<tr><td>{t[0]}</td><td>{t[1]}</td><td><span class='badge {t[2]}'>{t[2]}</span></td></tr>" for t in tasks])
    
    html = f\"\"\"
    <!DOCTYPE html>
    <html>
    <head>
        <title>Mendel Nexus Dashboard</title>
        <meta http-equiv="refresh" content="5">
        <style>
            body {{ background: #0f172a; color: #f8fafc; font-family: monospace; padding: 20px; }}
            h1 {{ color: #38bdf8; }}
            table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
            th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #334155; }}
            th {{ background: #1e293b; color: #38bdf8; }}
            .badge {{ padding: 4px 8px; border-radius: 4px; font-size: 12px; }}
            .badge.completed {{ background: #065f46; color: #34d399; }}
            .badge.processing {{ background: #92400e; color: #fbbf24; }}
            .badge.pending {{ background: #1e3a8a; color: #60a5fa; }}
        </style>
    </head>
    <body>
        <h1>Mendel Nexus Dashboard</h1>
        <p>Live Queue Status (Auto-refresh alle 5s)</p>
        <table>
            <tr><th>ID</th><th>Agent ID</th><th>Status</th></tr>
            {rows}
        </table>
    </body>
    </html>
    \"\"\"
    return html
"""
    parts = content.split('if __name__ == "__main__":')
    new_content = parts[0] + addition + '\nif __name__ == "__main__":' + parts[1]
    with open(path, "w") as f:
        f.write(new_content)
    print("[+] Dashboard erfolgreich hinzugefügt.")
else:
    print("[*] Dashboard bereits vorhanden.")
