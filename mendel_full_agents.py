import sqlite3
import time
import requests
import os
import urllib.parse

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"
N8N_WEBHOOK_URL = "http://localhost:5678/webhook/goldgraeber"

def init_all():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA journal_mode=WAL;")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS master_pipeline (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            source_url TEXT,
            affiliate_link TEXT,
            generated_copy TEXT,
            status TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def step1_scanner():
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
                
                cursor.execute("SELECT id FROM master_pipeline WHERE title = ?", (title,))
                if not cursor.fetchone():
                    cursor.execute("INSERT INTO master_pipeline (title, source_url, affiliate_link, status) VALUES (?, ?, ?, ?)", 
                                   (title, url, affiliate_link, "SCANNED"))
                    print(f"[1. SCANNER] Trend erfasst: {title}")
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"[SCAN-ERROR] {e}")

def step2_copywriter_agent():
    conn = sqlite3.connect(DB_PATH, timeout=15.0)
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, affiliate_link FROM master_pipeline WHERE status = 'SCANNED' LIMIT 1")
    task = cursor.fetchone()
    if task:
        task_id, title, link = task
        copy = f"🔥 Top-Tech Trend: {title}. Jetzt prüfen & Tool sichern: {link} #AI #Automation #Dev"
        
        cursor.execute("UPDATE master_pipeline SET generated_copy = ?, status = 'COPY_READY' WHERE id = ?", (copy, task_id))
        conn.commit()
        conn.close()
        print(f"[2. COPYWRITER] Werbetext generiert für ID {task_id}")
    else:
        conn.close()

def step3_publisher_bot():
    conn = sqlite3.connect(DB_PATH, timeout=15.0)
    cursor = conn.cursor()
    cursor.execute("SELECT id, generated_copy, affiliate_link FROM master_pipeline WHERE status = 'COPY_READY' LIMIT 1")
    task = cursor.fetchone()
    if task:
        task_id, copy, link = task
        cursor.execute("UPDATE master_pipeline SET status = 'DISPATCHED' WHERE id = ?", (task_id,))
        conn.commit()
        conn.close()
        
        payload = {"id": task_id, "post_text": copy, "url": link}
        try:
            requests.post(N8N_WEBHOOK_URL, json=payload, timeout=5)
            print(f"[3. PUBLISHER] Bot hat an n8n übergeben [ID: {task_id}]")
        except Exception:
            print(f"[3. PUBLISHER] n8n nicht erreichbar, wartet...")
    else:
        conn.close()

if __name__ == "__main__":
    init_all()
    print("Mendel Master Pipeline gestartet (Scanner -> Agent -> Bot)...")
    while True:
        step1_scanner()
        time.sleep(5)
        step2_copywriter_agent()
        time.sleep(5)
        step3_publisher_bot()
        time.sleep(5)
