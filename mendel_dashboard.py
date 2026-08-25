import sqlite3
import os

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def show_dashboard():
    print("========================================")
    print("      MENDEL MASTER DASHBOARD v2.0      ")
    print("========================================")
    
    if not os.path.exists(DB_PATH):
        print("[-] Datenbank nicht gefunden.")
        return

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # System Modus
    try:
        cursor.execute("SELECT value FROM system_state WHERE key = 'mode'")
        row = cursor.fetchone()
        print(f"[•] Betriebsmodus: {row[0] if row else 'Unbekannt'}")
    except Exception:
        print("[•] Betriebsmodus: N/A")

    # Produkte
    try:
        cursor.execute("SELECT COUNT(*) FROM digital_products")
        print(f"[•] Aktive Produkte: {cursor.fetchone()[0]}")
    except Exception:
        print("[•] Aktive Produkte: 0")

    # Offene Tasks
    try:
        cursor.execute("SELECT COUNT(*) FROM agent_tasks WHERE status = 'pending'")
        print(f"[•] Offene Agenten-Tasks: {cursor.fetchone()[0]}")
    except Exception:
        print("[•] Offene Agenten-Tasks: 0")

    conn.close()
    print("========================================")

if __name__ == "__main__":
    show_dashboard()
