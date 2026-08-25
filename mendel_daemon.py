import sqlite3
import time
import os

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def run_daemon():
    print("[*] Mendel-Daemon gestartet. Überwache SQLite-Warteschlange im WAL-Modus...")
    while True:
        try:
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            cursor.execute("SELECT id, task_payload FROM agent_tasks WHERE status = 'pending' LIMIT 1;")
            task = cursor.fetchone()
            
            if task:
                task_id, payload = task
                print(f"[+] Verarbeite Task #{task_id}: {payload}")
                cursor.execute("UPDATE agent_tasks SET status = 'completed' WHERE id = ?;", (task_id,))
                conn.commit()
            
            conn.close()
        except Exception as e:
            print(f"[-] Daemon-Fehler: {e}")
        
        time.sleep(5)

if __name__ == "__main__":
    run_daemon()
