import sqlite3
import os

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def show_logs():
    print("========================================")
    print("        MENDEL SYSTEM TASK LOGS         ")
    print("========================================")
    
    if not os.path.exists(DB_PATH):
        print("[-] Datenbank nicht gefunden.")
        return

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT id, task_payload, status FROM agent_tasks ORDER BY id DESC LIMIT 10")
        rows = cursor.fetchall()
        if not rows:
            print("[•] Keine Tasks in der Historie.")
        else:
            for row in rows:
                print(f"[{row[0]}] Status: {row[2]} | Payload: {row[1]}")
    except Exception as e:
        print(f"[-] Fehler beim Lesen der Logs: {e}")

    conn.close()
    print("========================================")

if __name__ == "__main__":
    show_logs()
