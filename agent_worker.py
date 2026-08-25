import sqlite3
import time

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def init_task_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS agent_tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_payload TEXT,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    cursor.execute("SELECT COUNT(*) FROM agent_tasks")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO agent_tasks (task_payload, status) VALUES (?, ?)", 
                       ("Optimiere Multi-Agent Swarm Kommunikations-Protokoll", "pending"))
    conn.commit()
    conn.close()

def process_queue():
    init_task_db()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT id, task_payload FROM agent_tasks WHERE status = 'pending' LIMIT 1")
    task = cursor.fetchone()
    
    if task:
        task_id, payload = task
        print(f"[+] Verarbeite Task #{task_id}: {payload}")
        
        cursor.execute("UPDATE agent_tasks SET status = 'processing' WHERE id = ?", (task_id,))
        conn.commit()
        
        time.sleep(1)
        
        cursor.execute("UPDATE agent_tasks SET status = 'completed' WHERE id = ?", (task_id,))
        conn.commit()
        print(f"[+] Task #{task_id} erfolgreich abgeschlossen.")
    else:
        print("[-] Keine offenen Tasks in der Warteschlange.")
    
    conn.close()

if __name__ == "__main__":
    process_queue()
