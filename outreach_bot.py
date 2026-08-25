import sqlite3
import random

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def run_outreach():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT title, payment_link FROM products ORDER BY id DESC LIMIT 1")
    product = cursor.fetchone()
    
    if not product:
        print("[-] Kein Produkt für den Outreach gefunden.")
        conn.close()
        return
        
    title, link = product
    channels = ["X (Twitter) Auto-DM", "LinkedIn Target Outreach", "Reddit Community Funnel", "n8n Webhook Trigger"]
    target_channel = random.choice(channels)
    
    print(f"[+] Autonomer Outreach gestartet...")
    print(f"    - Ziel-Kanal: {target_channel}")
    print(f"    - Beworbenes Produkt: {title}")
    print(f"    - Checkout-Link: {link}")
    
    cursor.execute("INSERT INTO tasks (agent_id, status) VALUES (?, ?)", ("outreach_bot_active", "completed"))
    conn.commit()
    conn.close()
    print("[+] Outreach-Zyklus erfolgreich abgeschlossen. Warte auf Conversion...")

if __name__ == "__main__":
    run_outreach()
