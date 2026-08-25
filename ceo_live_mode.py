import sqlite3
import os

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def activate_live_mode():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS system_state (
            key TEXT PRIMARY KEY,
            value TEXT
        )
    ''')
    cursor.execute("INSERT OR REPLACE INTO system_state (key, value) VALUES ('mode', 'LIVE_CASHFLOW')")
    conn.commit()
    conn.close()
    print("[+] CEO-Entscheidung ausgeführt: System läuft im ECHT-GELD-MODUS (LIVE).")

if __name__ == "__main__":
    activate_live_mode()
