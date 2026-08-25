import sqlite3, os, time, urllib.request, json

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"
WEBHOOK_URL = os.environ.get("N8N_WEBHOOK_URL", "http://localhost:5678/webhook/mendel-events")

print("Mendel Webhook Dispatcher gestartet...")
last_checked_id = 0

while True:
    if os.path.exists(DB_PATH):
        try:
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            cursor.execute("SELECT id, agent_id, action, status FROM tasks WHERE id > ? ORDER BY id ASC", (last_checked_id,))
            new_tasks = cursor.fetchall()
            conn.close()

            for task in new_tasks:
                task_id, agent_id, action, status = task
                last_checked_id = max(last_checked_id, task_id)
                payload = json.dumps({"task_id": task_id, "agent_id": agent_id, "action": action, "status": status}).encode("utf-8")
                
                req = urllib.request.Request(WEBHOOK_URL, data=payload, headers={"Content-Type": "application/json"})
                try:
                    with urllib.request.urlopen(req, timeout=3) as response:
                        pass
                except Exception:
                    # Webhook-Ziel optional, blockiert den Daemon nicht bei Inaktivität von n8n
                    pass
        except Exception as e:
            print(f"Dispatcher Fehler: {e}")
    time.sleep(3)
