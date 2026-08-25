import sqlite3

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def get_queue_stats():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT status, COUNT(*) FROM agent_tasks GROUP BY status;")
    stats = cursor.fetchall()
    conn.close()
    return dict(stats)

if __name__ == "__main__":
    print(f"[+] Aktuelle Queue-Metriken: {get_queue_stats()}")
