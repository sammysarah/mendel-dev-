import sqlite3
import os

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def finalize():
    print("[*] Optimiere SQLite Datenbank...")
    if os.path.exists(DB_PATH):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_status ON agent_tasks(status);")
        cursor.execute("VACUUM;")
        conn.commit()
        conn.close()
        print("[+] Datenbank erfolgreich optimiert und indiziert.")
    else:
        print("[!] Keine Datenbank zum Optimieren gefunden.")

if __name__ == "__main__":
    finalize()
