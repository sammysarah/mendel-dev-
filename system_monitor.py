import urllib.request
import sqlite3
import os

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def check_system():
    print("=== MENDEL INFRASTRUCTURE MONITOR ===")
    
    # 1. FastAPI / Webhook Bridge Check
    try:
        response = urllib.request.urlopen("http://127.0.0.1:8002/docs", timeout=2)
        print(f"[+] FastAPI Webhook Bridge (Port 8002): ONLINE (HTTP {response.getcode()})")
    except Exception:
        print("[-] FastAPI Webhook Bridge (Port 8002): OFFLINE ODER NICHT ERREICHBAR")

    # 2. SQLite Database Integrity Check
    if os.path.exists(DB_PATH):
        try:
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            cursor.execute("PRAGMA integrity_check;")
            result = cursor.fetchone()[0]
            conn.close()
            print(f"[+] SQLite Database: GESUND ({result})")
        except Exception as e:
            print(f"[-] SQLite Database Error: {e}")
    else:
        print("[-] SQLite Database: NICHT GEFUNDEN")

if __name__ == "__main__":
    check_system()
