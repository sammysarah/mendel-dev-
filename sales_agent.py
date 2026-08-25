import sqlite3
import requests

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def run_sales_pipeline():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM products")
    if cursor.fetchone()[0] == 0:
        conn.close()
        requests.post("http://127.0.0.1:8002/monetize/create-product?title=Mendel%20Autonomous%20Workflow%20Kit&amount_cents=4900")
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

    cursor.execute("SELECT title, payment_link FROM products ORDER BY id DESC LIMIT 1")
    product = cursor.fetchone()
    conn.close()

    if product:
        title, link = product
        print(f"[+] Aktiver Sales-Funnel bereitgestellt:")
        print(f"    - Produkt: {title}")
        print(f"    - Checkout-URL: {link}")
    else:
        print("[-] Kein Produkt gefunden.")

if __name__ == "__main__":
    run_sales_pipeline()
