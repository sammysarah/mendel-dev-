import sqlite3

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def list_products_with_checkout():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, price_eur FROM digital_products")
    print("=== MENDEL CHECKOUT SYSTEM ===")
    for row in cursor.fetchall():
        prod_id, title, price = row
        print(f"[{prod_id}] {title} — {price:.2f} EUR")
        print(f"    -> Checkout Webhook Endpoint: http://127.0.0.1:8002/webhook/stripe")
    conn.close()

if __name__ == "__main__":
    list_products_with_checkout()
