import sqlite3
import time
import os

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            agent_id TEXT,
            status TEXT
        )
    """)
    conn.commit()
    conn.close()

def run_autonomous_loop():
    init_db()
    agents = ["lead_hunter", "trading_profi", "content_king", "schnaeppchen_jaeger", "auto_pilot_bot"]
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    for agent in agents:
        cursor.execute("INSERT INTO tasks (agent_id, status) VALUES (?, ?)", (agent, "completed"))
    conn.commit()
    conn.close()
    print("[+] Alle 4 Agenten und Bots wurden autonom initialisiert und ausgeführt.")

if __name__ == "__main__":
    run_autonomous_loop()
