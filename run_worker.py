import sqlite3

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def execute_tasks():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, task_payload FROM agent_tasks WHERE status = 'pending'")
    tasks = cursor.fetchall()
    
    if not tasks:
        print("[+] Keine offenen Agenten-Tasks vorhanden.")
    else:
        for task_id, payload in tasks:
            print(f"[ Verarbeitung ] Task #{task_id}: {payload}")
            cursor.execute("UPDATE agent_tasks SET status = 'completed' WHERE id = ?", (task_id,))
        conn.commit()
        print("[+] Alle anstehenden Tasks erfolgreich abgearbeitet.")
    
    conn.close()

if __name__ == "__main__":
    execute_tasks()
