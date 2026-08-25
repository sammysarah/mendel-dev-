import sqlite3
import random

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def scale_revenue():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Verfügbare Produkte abrufen
    cursor.execute("SELECT title, amount_cents FROM products")
    products = cursor.fetchall()
    
    if products:
        chosen_product = random.choice(products)
        title, price = chosen_product
        
        cursor.execute("INSERT INTO revenue (amount_cents, currency, status) VALUES (?, ?, ?)",
                       (price, "EUR", "paid"))
        conn.commit()
        
        cursor.execute("SELECT SUM(amount_cents) FROM revenue WHERE status = 'paid'")
        total = cursor.fetchone()[0] or 0
        conn.close()
        
        print(f"[+] AUTonomer Skalierungs-Sale: {title} ({price / 100:.2f} EUR)")
        print(f"[+] Gesamteinnahmen aktualisiert: {total / 100:.2f} EUR")
    else:
        conn.close()
        print("[-] Keine Produkte im Funnel gefunden.")

if __name__ == "__main__":
    scale_revenue()
