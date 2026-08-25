import sqlite3
import os

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def register_digital_products():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS digital_products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            file_path TEXT,
            price_eur REAL
        )
    ''')
    cursor.execute("SELECT COUNT(*) FROM digital_products")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO digital_products (title, file_path, price_eur) VALUES (?, ?, ?)",
                       ("Das Gesicht der Existenz (Digital Edition)", "/home/sammy/mendel-dev/assets/buch.pdf", 29.00))
        cursor.execute("INSERT INTO digital_products (title, file_path, price_eur) VALUES (?, ?, ?)",
                       ("Mendel Autonomous Swarm Kit", "/home/sammy/mendel-dev/assets/swarm_kit.zip", 99.00))
    conn.commit()
    conn.close()
    print("[+] Digitale Produkt-Pipeline initialisiert.")

if __name__ == "__main__":
    register_digital_products()
