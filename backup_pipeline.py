import os
import shutil
import datetime

BACKUP_DIR = "/home/sammy/mendel-dev/backups"
DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def run_backup():
    os.makedirs(BACKUP_DIR, exist_ok=True)
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    target_backup = os.path.join(BACKUP_DIR, f"nexus_queue_backup_{timestamp}.db")
    
    if os.path.exists(DB_PATH):
        shutil.copy(DB_PATH, target_backup)
        print(f"[+] Backup erfolgreich erstellt: {target_backup}")
    else:
        print("[-] Keine Datenbank für das Backup gefunden.")

if __name__ == "__main__":
    run_backup()
