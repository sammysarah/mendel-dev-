import sqlite3, os, time

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

print("Mendel Worker Daemon gestartet...")
while True:
    if os.path.exists(DB_PATH):
        try:
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            cursor.execute("SELECT id, action FROM tasks WHERE status = 'pending' LIMIT 1")
            task = cursor.fetchone()
            if task:
                task_id, action = task
                print(f"Verarbeite Task #{task_id}: {action}...")
                cursor.execute("UPDATE tasks SET status = 'running' WHERE id = ?", (task_id,))
                conn.commit()
                time.sleep(2) # Simulation der Ausführung
                cursor.execute("UPDATE tasks SET status = 'completed' WHERE id = ?", (task_id,))
                conn.commit()
                print(f"Task #{task_id} abgeschlossen.")
            conn.close()
        except Exception as e:
            print(f"Worker Fehler: {e}")
    time.sleep(2)
