import sqlite3, time, requests, os

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"
N8N_WEBHOOK_URL = "http://localhost:5678/webhook/goldgraeber"

def init_system():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA journal_mode=WAL;")
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS live_cash_engine (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT,
            source_url TEXT,
            status TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def live_trend_scanner():
    try:
        res = requests.get("https://hacker-news.firebaseio.com/v0/topstories.json", timeout=5)
        top_ids = res.json()[:3]
        conn = sqlite3.connect(DB_PATH, timeout=15.0)
        cursor = conn.cursor()
        for item_id in top_ids:
            item_res = requests.get(f"https://hacker-news.firebaseio.com/v0/item/{item_id}.json", timeout=5)
            item_data = item_res.json()
            title = item_data.get("title", "Unknown Trend")
            url = item_data.get("url", "https://news.ycombinator.com")
            cursor.execute("SELECT id FROM live_cash_engine WHERE product_name = ?", (title,))
            if not cursor.fetchone():
                cursor.execute("INSERT INTO live_cash_engine (product_name, source_url, status) VALUES (?, ?, ?)", (title, url, "LIVE_DETECTED"))
                print(f"[LIVE-SCANNER] Echter Trend gefunden: {title}")
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"[ERROR] Scanner-Fehler: {e}")

def live_webhook_executor():
    conn = sqlite3.connect(DB_PATH, timeout=15.0)
    cursor = conn.cursor()
    cursor.execute("SELECT id, product_name, source_url FROM live_cash_engine WHERE status = 'LIVE_DETECTED' LIMIT 1")
    task = cursor.fetchone()
    if task:
        task_id, product, url = task
        cursor.execute("UPDATE live_cash_engine SET status = 'DISPATCHED' WHERE id = ?", (task_id,))
        conn.commit()
        conn.close()
        payload = {"id": task_id, "product": product, "url": url}
        try:
            requests.post(N8N_WEBHOOK_URL, json=payload, timeout=5)
            print(f"[WEBHOOK] An n8n gesendet: {product}")
        except Exception:
            print(f"[WEBHOOK] n8n offline, Daten lokal markiert für ID {task_id}")
    else:
        conn.close()

if __name__ == "__main__":
    init_system()
    print("Mendel Live Engine (Real-World API) gestartet...")
    while True:
        live_trend_scanner()
        time.sleep(10)
        live_webhook_executor()
        time.sleep(10)
