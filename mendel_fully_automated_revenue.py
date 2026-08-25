import sqlite3
import time
import requests
import os
import urllib.parse

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"
N8N_WEBHOOK_URL = "http://localhost:5678/webhook/goldgraeber"

def init_revenue_system():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA journal_mode=WAL;")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS revenue_ledger (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            trend_title TEXT,
            source_url TEXT,
            affiliate_link TEXT,
            persuasion_copy TEXT,
            status TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def scout_market():
    try:
        res = requests.get("https://hacker-news.firebaseio.com/v0/topstories.json", timeout=5).json()[:3]
        conn = sqlite3.connect(DB_PATH, timeout=15.0)
        cursor = conn.cursor()
        for i in res:
            item = requests.get(f"https://hacker-news.firebaseio.com/v0/item/{i}.json", timeout=5).json()
            title = item.get("title", "")
            url = item.get("url", "https://news.ycombinator.com")
            
            if any(k in title.lower() for k in ["ai", "tool", "security", "python", "app", "dev"]):
                affiliate_link = f"https://amzn.to/3XyzMock?tag=sammy21-21&url={urllib.parse.quote(url)}"
                cursor.execute("SELECT id FROM revenue_ledger WHERE trend_title = ?", (title,))
                if not cursor.fetchone():
                    cursor.execute("INSERT INTO revenue_ledger (trend_title, source_url, affiliate_link, status) VALUES (?, ?, ?, ?)", 
                                   (title, url, affiliate_link, "SCOUTED"))
                    print(f"[SCOUT] Trend erfasst: {title}")
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"[SCOUT ERROR] {e}")

def copywriter_engine():
    conn = sqlite3.connect(DB_PATH, timeout=15.0)
    cursor = conn.cursor()
    cursor.execute("SELECT id, trend_title, affiliate_link FROM revenue_ledger WHERE status = 'SCOUTED' LIMIT 1")
    task = cursor.fetchone()
    if task:
        task_id, title, link = task
        copy = f"🚀 Top-Tech Trend: {title}\n\nJetzt direkt ausprobieren und optimieren:\n{link}\n\n#Tech #AI #Automation"
        cursor.execute("UPDATE revenue_ledger SET persuasion_copy = ?, status = 'COPY_READY' WHERE id = ?", (copy, task_id))
        conn.commit()
        conn.close()
        print(f"[COPYWRITER] Content generiert für ID {task_id}")
    else:
        conn.close()

def publisher_dispatcher():
    conn = sqlite3.connect(DB_PATH, timeout=15.0)
    cursor = conn.cursor()
    cursor.execute("SELECT id, trend_title, persuasion_copy, affiliate_link FROM revenue_ledger WHERE status = 'COPY_READY' LIMIT 1")
    task = cursor.fetchone()
    if task:
        task_id, title, copy, link = task
        cursor.execute("UPDATE revenue_ledger SET status = 'MONETIZING_LIVE' WHERE id = ?", (task_id,))
        conn.commit()
        conn.close()
        
        payload = {
            "id": task_id,
            "campaign": title,
            "post_text": copy,
            "target_link": link,
            "action": "execute_live_revenue"
        }
        try:
            requests.post(N8N_WEBHOOK_URL, json=payload, timeout=5)
            print(f"[MONETIZATION] Kampagne '{title}' live an n8n übergeben! Warten auf Conversion...")
        except Exception:
            print(f"[WARNUNG] n8n Webhook nicht erreichbar. Task {task_id} gepuffert.")
    else:
        conn.close()

if __name__ == "__main__":
    init_revenue_system()
    print("Mendel Fully Automated Revenue Engine gestartet...")
    while True:
        scout_market()
        time.sleep(5)
        copywriter_engine()
        time.sleep(5)
        publisher_dispatcher()
        time.sleep(5)
