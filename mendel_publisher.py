import sqlite3
import time
import requests
import os
import urllib.parse

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"
N8N_WEBHOOK_URL = "http://localhost:5678/webhook/goldgraeber"

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA journal_mode=WAL;")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS publisher_queue (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            source_url TEXT,
            affiliate_link TEXT,
            status TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def scan_and_queue():
    try:
        res = requests.get("https://hacker-news.firebaseio.com/v0/topstories.json", timeout=5).json()[:3]
        conn = sqlite3.connect(DB_PATH, timeout=15.0)
        cursor = conn.cursor()
        for i in res:
            item = requests.get(f"https://hacker-news.firebaseio.com/v0/item/{i}.json", timeout=5).json()
            title = item.get("title", "")
            url = item.get("url", "https://news.ycombinator.com")
            
            if any(k in title.lower() for k in ["ai", "tool", "security", "python", "app", "dev"]):
                affiliate_link = f"https://amzn.to/mock-ref?tag=sammy-21&url={urllib.parse.quote(url)}"
                
                cursor.execute("SELECT id FROM publisher_queue WHERE title = ?", (title,))
                if not cursor.fetchone():
                    cursor.execute("INSERT INTO publisher_queue (title, source_url, affiliate_link, status) VALUES (?, ?, ?, ?)", 
                                   (title, url, affiliate_link, "QUEUED"))
                    print(f"[QUEUED] {title}")
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"[ERROR] {e}")

def dispatch_to_n8n():
    conn = sqlite3.connect(DB_PATH, timeout=15.0)
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, affiliate_link FROM publisher_queue WHERE status = 'QUEUED' LIMIT 1")
    task = cursor.fetchone()
    if task:
        task_id, title, link = task
        cursor.execute("UPDATE publisher_queue SET status = 'SENT' WHERE id = ?", (task_id,))
        conn.commit()
        conn.close()
        
        payload = {"id": task_id, "title": title, "link": link}
        try:
            requests.post(N8N_WEBHOOK_URL, json=payload, timeout=5)
            print(f"[DISPATCHED] An n8n gesendet: {title}")
        except Exception:
            print("[WARNUNG] n8n Webhook nicht erreichbar.")
    else:
        conn.close()

if __name__ == "__main__":
    init_db()
    print("Mendel Publisher Engine gestartet...")
    while True:
        scan_and_queue()
        time.sleep(10)
        dispatch_to_n8n()
        time.sleep(10)
