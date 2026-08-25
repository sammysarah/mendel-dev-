import sqlite3
import random

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def simulate_sale():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    products = [
        ("Das Gesicht der Existenz (Digital Edition)", 2900),
        ("Mendel Autonomous Swarm Kit", 9900)
    ]
    title, amount = random.choice(products)
    
    # Korrigiertes Schema entsprechend der tatsächlichen Tabellenstruktur
    cursor.execute("INSERT INTO revenue (amount_cents, status) VALUES (?, 'paid')", (amount,))
    license_key = f"MENDEL-{random.randint(1000,9999)}-{random.randint(1000,9999)}"
    cursor.execute("INSERT INTO licenses (license_key, product_title, status) VALUES (?, ?, 'active')", (license_key, title))
    
    conn.commit()
    conn.close()
    print(f"[+] Verkauf simuliert: {title} ({amount/100.0:.2f} EUR) | Key: {license_key}")

if __name__ == "__main__":
    simulate_sale()
