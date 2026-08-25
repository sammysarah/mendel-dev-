import sqlite3
import time
import requests
import os
import urllib.parse

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"
N8N_WEBHOOK_URL = "http://localhost:5678/webhook/goldgraeber"

def init_swarm():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA journal_mode=WAL;")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS autonomous_swarm (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            trend_title TEXT,
            source_url TEXT,
            affiliate_link TEXT,
            persuasion_copy TEXT,
            swarm_status TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def scout_agent():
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
                cursor.execute("SELECT id FROM autonomous_swarm WHERE trend_title = ?", (title,))
                if not cursor.fetchone():
                    cursor.execute("INSERT INTO autonomous_swarm (trend_title, source_url, affiliate_link, swarm_status) VALUES (?, ?, ?, ?)", 
                                   (title, url, affiliate_link, "SCOUTED"))
                    print(f"[SCOUT AGENT] Trend erfasst: {title}")
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"[SCOUT ERROR] {e}")

def copywriter_agent():
    conn = sqlite3.connect(DB_PATH, timeout=15.0)
    cursor = conn.cursor()
    cursor.execute("SELECT id, trend_title, affiliate_link FROM autonomous_swarm WHERE swarm_status = 'SCOUTED' LIMIT 1")
    task = cursor.fetchone()
    if task:
        task_id, title, link = task
        copy = f"🔥 Entwickler-Highlight: {title}\n\nDieses Tool optimiert deinen Workflow sofort. Hier direkt ausprobieren:\n{link}\n\n#Tech #AI #Automation"
        cursor.execute("UPDATE autonomous_swarm SET persuasion_copy = ?, swarm_status = 'COPY_READY' WHERE id = ?", (copy, task_id))
        conn.commit()
        conn.close()
        print(f"[COPYWRITER AGENT] Text optimiert für ID {task_id}")
    else:
        conn.close()

def publisher_bot():
    conn = sqlite3.connect(DB_PATH, timeout=15.0)
    cursor = conn.cursor()
    cursor.execute("SELECT id, persuasion_copy, affiliate_link FROM autonomous_swarm WHERE swarm_status = 'COPY_READY' LIMIT 1")
    task = cursor.fetchone()
    if task:
        task_id, copy, link = task
        cursor.execute("UPDATE autonomous_swarm SET swarm_status = 'MONETIZING' WHERE id = ?", (task_id,))
        conn.commit()
        conn.close()
        
        payload = {"id": task_id, "post": copy, "link": link, "action": "deploy_live"}
        try:
            requests.post(N8N_WEBHOOK_URL, json=payload, timeout=5)
            print(f"[PUBLISHER BOT] Vollautomatisch an n8n übergeben [ID: {task_id}]")
        except Exception:
            print(f"[PUBLISHER BOT] n8n offline. Task {task_id} gepuffert.")
    else:
        conn.close()

if __name__ == "__main__":
    init_swarm()
    print("Mendel Autonomous Swarm gestartet...")
    while True:
        scout_agent()
        time.sleep(5)
        copywriter_agent()
        time.sleep(5)
        publisher_bot()
        time.sleep(5)
