import sqlite3, time, requests, os
DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def init():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA journal_mode=WAL;")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS profit_levers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            keyword TEXT,
            affiliate_offer TEXT,
            commission_potential REAL,
            status TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def scan():
    try:
        res = requests.get("https://hacker-news.firebaseio.com/v0/topstories.json", timeout=5).json()[:3]
        conn = sqlite3.connect(DB_PATH, timeout=15.0)
        cursor = conn.cursor()
        for i in res:
            item = requests.get(f"https://hacker-news.firebaseio.com/v0/item/{i}.json", timeout=5).json()
            title = item.get("title", "")
            if any(k in title.lower() for k in ["ai", "tool", "security", "python", "app"]):
                comm = 75.0
                cursor.execute("SELECT id FROM profit_levers WHERE keyword = ?", (title,))
                if not cursor.fetchone():
                    cursor.execute("INSERT INTO profit_levers (keyword, affiliate_offer, commission_potential, status) VALUES (?, ?, ?, ?)", (title, "Auto-Affiliate", comm, "READY"))
                    print(f"[PROFIT] Hebel aktiv: {title} (${comm})")
        conn.commit()
        conn.close()
    except Exception as e:
        print(e)

def run():
    conn = sqlite3.connect(DB_PATH, timeout=15.0)
    cursor = conn.cursor()
    cursor.execute("SELECT id, keyword FROM profit_levers WHERE status = 'READY' LIMIT 1")
    t = cursor.fetchone()
    if t:
        cursor.execute("UPDATE profit_levers SET status = 'MONETIZING' WHERE id = ?", (t[0],))
        conn.commit()
        print(f"[MONEY] Monetarisierung läuft für: {t[1]}")
    conn.close()

if __name__ == "__main__":
    init()
    while True:
        scan()
        time.sleep(8)
        run()
        time.sleep(8)
