import sqlite3
import datetime

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def init_revenue_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS revenue (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount_cents INTEGER,
            currency TEXT,
            status TEXT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def simulate_sale(amount_cents: int = 2900):
    init_revenue_db()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO revenue (amount_cents, currency, status) VALUES (?, ?, ?)",
                   (amount_cents, "EUR", "paid"))
    conn.commit()
    
    cursor.execute("SELECT SUM(amount_cents) FROM revenue WHERE status = 'paid'")
    total = cursor.fetchone()[0] or 0
    conn.close()
    
    print(f"[+] NEUER UMSATZ REGISTRIERT: {amount_cents / 100:.2f} EUR")
    print(f"[+] Gesamteinnahmen bis jetzt: {total / 100:.2f} EUR")

if __name__ == "__main__":
    simulate_sale()
