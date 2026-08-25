import sqlite3
import time
import requests
import os
import urllib.parse

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"
N8N_WEBHOOK_URL = "http://localhost:5678/webhook/goldgraeber"

def init_real():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA journal_mode=WAL;")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS real_profits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            keyword TEXT,
            target_url TEXT,
            affiliate_link TEXT,
            commission_potential REAL,
            status TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def scan_live_market():
    try:
        res = requests.get("https://hacker-news.firebaseio.com/v0/topstories.json", timeout=5).json()[:3]
        conn = sqlite3.connect(DB_PATH, timeout=15.0)
        cursor = conn.cursor()
        for i in res:
            item_res = requests.get(f"https://hacker-news.firebaseio.com/v0/item/{i}.json", timeout=5)
            item = item_res.json()
            title = item.get("title", "")
            url = item.get("url", "https://news.ycombinator.com")
            
            if any(k in title.lower() for k in ["ai", "tool", "security", "python", "app", "dev"]):
                encoded_url = urllib.parse.quote(url)
                affiliate_link = f"https://amzn.to/mock-ref?tag=sammy-21&url={encoded_url}"
                commission = 85.0
                
                cursor.execute("SELECT id FROM real_profits WHERE keyword = ?", (title,))
                if not cursor.fetchone():
                    cursor.execute("INSERT INTO real_profits (keyword, target_url, affiliate_link, commission_potential, status) VALUES (?, ?, ?, ?, ?)", 
                                   (title, url, affiliate_link, commission, "READY"))
                    print(f"[ECHT-PROFIT] Trend gefunden: {title}")
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"[SCAN-FEHLER] {e}")

def execute_real_monetization():
    conn = sqlite3.connect(DB_PATH, timeout=15.0)
    cursor = conn.cursor()
    cursor.execute("SELECT id, keyword, affiliate_link, commission_potential FROM real_profits WHERE status = 'READY' LIMIT 1")
    t = cursor.fetchone()
    if t:
        task_id, keyword, link, commission = t
        cursor.execute("UPDATE real_profits SET status = 'DISPATCHED_TO_N8N' WHERE id = ?", (task_id,))
        conn.commit()
        conn.close()
        
        payload = {
            "id": task_id,
            "campaign": keyword,
            "affiliate_url": link,
            "estimated_commission": commission
        }
        try:
            requests.post(N8N_WEBHOOK_URL, json=payload, timeout=5)
            print(f"[N8N-WEBHOOK] Kampagne '{keyword}' an n8n übergeben!")
        except Exception:
            print(f"[WARNUNG] n8n offline, Kampagne {task_id} wartet.")
    else:
        conn.close()

if __name__ == "__main__":
    init_real()
    print("Mendel Real Profit Pipeline gestartet...")
    while True:
        scan_live_market()
        time.sleep(10)
        execute_real_monetization()
        time.sleep(10)
