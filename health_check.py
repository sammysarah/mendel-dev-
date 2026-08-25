import os
import sqlite3
import urllib.request

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def check_system():
    print("========================================")
    print("        MENDEL SYSTEM HEALTH CHECK      ")
    print("========================================")
    
    # 1. Database Check
    db_exists = os.path.exists(DB_PATH)
    print(f"[{'✔' if db_exists else '✘'}] SQLite Database: {'Active' if db_exists else 'Missing'}")
    
    # 2. FastAPI Bridge Check (Port 8002)
    try:
        res = urllib.request.urlopen("http://127.0.0.1:8002/docs", timeout=2)
        print(f"[✔] FastAPI Bridge (Port 8002): Online (HTTP {res.getcode()})")
    except Exception:
        print("[✘] FastAPI Bridge (Port 8002): Offline")
        
    # 3. n8n Server Check (Port 5678)
    try:
        res = urllib.request.urlopen("http://127.0.0.1:5678/", timeout=2)
        print(f"[✔] n8n Server (Port 5678): Online (HTTP {res.getcode()})")
    except Exception:
        print("[✘] n8n Server (Port 5678): Offline")
        
    print("========================================")

if __name__ == "__main__":
    check_system()
