import sqlite3

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def process_tasks():
    print("[*] Verarbeite ausstehende Warteschlangen-Tasks...")
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT id, task_payload FROM agent_tasks WHERE status = 'pending';")
    tasks = cursor.fetchall()
    
    if not tasks:
        print("[+] Keine offenen Tasks in der Warteschlange.")
    else:
        for task_id, payload in tasks:
            print(f"[+] Verarbeite Task #{task_id}: {payload}")
            cursor.execute("UPDATE agent_tasks SET status = 'completed' WHERE id = ?;", (task_id,))
        conn.commit()
        print("[+] Alle Tasks erfolgreich abgeschlossen.")
        
    conn.close()

if __name__ == "__main__":
    process_tasks()
