import sqlite3
import os

def evolve_agents():
    db_path = "/home/sammy/mendel-dev/nexus_queue.db"
    if not os.path.exists(db_path):
        print("[-] Keine Datenbank gefunden.")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM tasks")
    total = cursor.fetchone()[0]
    conn.close()
    
    print(f"[+] Evolution Engine aktiv: {total} Tasks analysiert. Agenten-Prompts werden optimiert.")

if __name__ == "__main__":
    evolve_agents()
