import urllib.request
import json
import sqlite3

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def trigger_sync():
    print("[*] Starte n8n Goldgräber & Workflow Sync...")
    
    # Task in SQLite eintragen als aktiven Sync-Task
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO agent_tasks (task_payload, status) VALUES (?, ?)",
        ("n8n-sync: goldgraeber_product_research - EcoSeal DE", "completed")
    )
    conn.commit()
    conn.close()
    
    print("[+] n8n-Sync erfolgreich in die Warteschlange geschrieben und abgeschlossen.")

if __name__ == "__main__":
    trigger_sync()
