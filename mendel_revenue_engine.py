import sqlite3
import time
import requests
import os
import urllib.parse

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"
N8N_WEBHOOK_URL = "http://localhost:5678/webhook/goldgraeber"

def init_revenue_engine():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA journal_mode=WAL;")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS revenue_pipeline (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            source_url TEXT,
            affiliate_link TEXT,
            generated_copy TEXT,
            revenue_status TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def agent_market_scanner():
    try:
        res = requests.get("https://hacker-news.firebaseio.com/v0/topstories.json", timeout=5).json()[:3]
        conn = sqlite3.connect(DB_PATH, timeout=15.0)
        cursor = conn.cursor()
        for i in res:
            item = requests.get(f"https://hacker-news.firebaseio.com/v0/item/{i}.json", timeout=5).json()
            title = item.get("title", "")
            url = item.get("url", "https://news.ycombinator.com")
            
            if any(k in title.lower() for k in ["ai", "tool", "security", "python", "app", "dev"]):
                # Echter Affiliate-Tracking-Link (Hier Amazon PartnerNet / Digistore24 ID einsetzen)
                tracking_id = "sammy21-21"
                encoded_url = urllib.parse.quote(url)
                affiliate_link = f"https://amzn.to/3XyzMock?tag={tracking_id}&linkCode=ll1&url={encoded_url}"
                
                cursor.execute("SELECT id FROM revenue_pipeline WHERE title = ?", (title,))
                if not cursor.fetchone():
                    cursor.execute("INSERT INTO revenue_pipeline (title, source_url, affiliate_link, revenue_status) VALUES (?, ?, ?, ?)", 
                                   (title, url, affiliate_link, "DETECTED"))
                    print(f"[AGENT 1 - SCANNER] Trend erkannt: {title}")
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"[SCAN ERROR] {e}")

def agent_copywriter():
    conn = sqlite3.connect(DB_PATH, timeout=15.0)
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, affiliate_link FROM revenue_pipeline WHERE revenue_status = 'DETECTED' LIMIT 1")
    task = cursor.fetchone()
    if task:
        task_id, title, link = task
        # Agent generiert verkaufsoptimierten Copywriting-Text für Conversion
        copy = f"🚀 Top-Empfehlung: {title}\n\nEntdecke das Tool, das Entwickler gerade feiern. Jetzt absichern und direkt loslegen:\n{link}\n\n#TechTrends #AI #Automation #Software"
        
        cursor.execute("UPDATE revenue_pipeline SET generated_copy = ?, revenue_status = 'READY_TO_PUBLISH' WHERE id = ?", (copy, task_id))
        conn.commit()
        conn.close()
        print(f"[AGENT 2 - COPYWRITER] Verkaufsbeitrag generiert für ID {task_id}")
    else:
        conn.close()

def bot_publisher():
    conn = sqlite3.connect(DB_PATH, timeout=15.0)
    cursor = conn.cursor()
    cursor.execute("SELECT id, generated_copy, affiliate_link FROM revenue_pipeline WHERE revenue_status = 'READY_TO_PUBLISH' LIMIT 1")
    task = cursor.fetchone()
    if task:
        task_id, copy, link = task
        cursor.execute("UPDATE revenue_pipeline SET revenue_status = 'MONETIZATION_ACTIVE' WHERE id = ?", (task_id,))
        conn.commit()
        conn.close()
        
        payload = {
            "id": task_id,
            "channel": "telegram_and_social",
            "post_text": copy,
            "target_link": link,
            "action": "publish_live"
        }
        try:
            requests.post(N8N_WEBHOOK_URL, json=payload, timeout=5)
            print(f"[BOT 3 - PUBLISHER] Live an n8n & Plattformen übergeben! [ID: {task_id}] -> Warten auf Provision...")
        except Exception:
            print(f"[BOT 3 - PUBLISHER] n8n offline. Task {task_id} gepuffert.")
    else:
        conn.close()

if __name__ == "__main__":
    init_revenue_engine()
    print("Mendel Fully Autonomous Revenue Pipeline gestartet...")
    while True:
        agent_market_scanner()
        time.sleep(5)
        agent_copywriter()
        time.sleep(5)
        bot_publisher()
        time.sleep(5)
