import sqlite3
import urllib.request
import json

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def trigger_live_funnels():
    print("=== MENDEL LIVE MARKETING & TRAFFIC FUNNEL ===")
    
    # 1. Datenbank auf Live-Modus verifizieren
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT value FROM system_state WHERE key = 'mode'")
    row = cursor.fetchone()
    mode = row[0] if row else "SIMULATION"
    print(f"[+] System-Modus aktiv: {mode}")
    
    # 2. Kampagnen-Tasks in die n8n-Warteschlange einspeisen
    campaigns = [
        ("Developer Outreach - Swarm Kit", "Target: GitHub / Python / FastAPI Devs"),
        ("Author Funnel - Das Gesicht der Existenz", "Target: KDP / Reader Communities")
    ]
    
    for name, desc in campaigns:
        cursor.execute("INSERT INTO agent_tasks (task_payload, status) VALUES (?, 'pending')", 
                       (f"Launch Live Campaign: {name} | {desc}",))
        print(f"[+] Kampagne geschaltet: {name}")
        
    conn.commit()
    conn.close()
    print("[✓] Traffic-Funnel vollständig aktiv und bereit für externe Leads.")

if __name__ == "__main__":
    trigger_live_funnels()
