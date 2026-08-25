import sqlite3
import random

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def run_omni_outreach():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT title, payment_link FROM products ORDER BY RANDOM() LIMIT 1")
    product = cursor.fetchone()
    conn.close()
    
    if product:
        title, link = product
        channels = [
            "Cold Email Sequence (SMTP Target)",
            "Automated Social Media Post (X / LinkedIn)",
            "Community Thread Automation (Reddit / Discord)",
            "n8n Webhook Broadcast"
        ]
        chosen = random.choice(channels)
        print(f"[+] Omni-Channel Bot aktiv:")
        print(f"    - Kanal: {chosen}")
        print(f"    - Produkt: {title}")
        print(f"    - Link: {link}")

if __name__ == "__main__":
    run_omni_outreach()
