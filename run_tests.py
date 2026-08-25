import sqlite3
import os

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def test_database_connection():
    print("[*] Starte Test-Suite für Mendel Agent DB...")
    assert os.path.exists(DB_PATH), "Database does not exist!"
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM agent_tasks;")
    count = cursor.fetchone()[0]
    conn.close()
    
    print(f"[+] Test erfolgreich: {count} Tasks in der Datenbank verifiziert.")

if __name__ == "__main__":
    test_database_connection()
