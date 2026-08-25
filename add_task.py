import sqlite3
import sys

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def add_new_task():
    if len(sys.argv) < 2:
        print("[-] Nutzung: python3 add_task.py 'Dein Task Payload'")
        return
    
    payload = sys.argv[1]
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO agent_tasks (task_payload, status) VALUES (?, ?)",
        (payload, "pending")
    )
    conn.commit()
    conn.close()
    print(f"[+] Task erfolgreich eingereiht: '{payload}' (Status: pending)")

if __name__ == "__main__":
    add_new_task()
