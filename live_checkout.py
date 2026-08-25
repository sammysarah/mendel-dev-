import sqlite3

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def generate_links():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, price_eur FROM digital_products")
    print("=== MENDEL LIVE CHECKOUT LINKS ===")
    for row in cursor.fetchall():
        prod_id, title, price = row
        print(f"[ Produkt {prod_id} ] {title}")
        print(f"  -> Preis: {price:.2f} EUR")
        print(f"  -> Endpoint: http://127.0.0.1:8002/webhook/stripe")
    conn.close()

if __name__ == "__main__":
    generate_links()
