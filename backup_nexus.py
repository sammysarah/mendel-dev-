import sqlite3
import shutil
import os

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"
BACKUP_PATH = "/home/sammy/mendel-dev/nexus_queue_backup.db"

def backup_db():
    if os.path.exists(DB_PATH):
        shutil.copy2(DB_PATH, BACKUP_PATH)
        print(f"[+] Erfolgreiches Backup erstellt: {BACKUP_PATH}")
    else:
        print("[-] Datenbank nicht gefunden.")

if __name__ == "__main__":
    backup_db()
