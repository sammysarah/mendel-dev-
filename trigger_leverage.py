import sqlite3
import json

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def activate_high_yield_leverage():
    print("[*] Aktiviere lukrativsten Hebel: n8n Traffic- & Conversion-Trichter...")
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Task für vollautomatische Conversion-Optimierung einreihen
    cursor.execute(
        "INSERT INTO agent_tasks (task_payload, status) VALUES (?, ?)",
        ("leverage-pipeline: auto_funnel_optimization - EcoSeal DE", "pending")
    )
    conn.commit()
    conn.close()
    
    print("[+] Hebel-Task erfolgreich in die SQLite-Warteschlange injiziert.")

if __name__ == "__main__":
    activate_high_yield_leverage()
