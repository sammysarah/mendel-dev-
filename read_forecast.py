import sqlite3

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def read_latest_forecast():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, task_payload, status FROM agent_tasks ORDER BY id DESC LIMIT 3;")
    rows = cursor.fetchall()
    print("[*] Letzte Tasks in der Warteschlange:")
    for row in rows:
        print(f"ID: {row[0]} | Payload: {row[1]} | Status: {row[2]}")
    conn.close()

if __name__ == "__main__":
    read_latest_forecast()
