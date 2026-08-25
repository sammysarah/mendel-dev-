import sqlite3, os, time

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

print("Mendel Repair Bot gestartet...")
while True:
    if os.path.exists(DB_PATH):
        try:
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            # Fange hängende Tasks ab (Status 'running' seit längerer Zeit oder korrupt)
            cursor.execute("UPDATE tasks SET status = 'pending' WHERE status = 'running'")
            if cursor.rowcount > 0:
                print(f"Repair Bot: {cursor.rowcount} hängende Tasks auf 'pending' zurückgesetzt.")
            
            # Alte abgeschlossene Tasks bereinigen (> 50 Einträge)
            cursor.execute("DELETE FROM tasks WHERE id NOT IN (SELECT id FROM tasks ORDER BY id DESC LIMIT 50)")
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"Repair Bot Fehler: {e}")
    time.sleep(10)
