import sqlite3, time, random, os
DB_PATH = "nexus_queue.db"

def init_system():
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA journal_mode=WAL;")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cash_engine (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lever_name TEXT,
            projectED_revenue REAL,
            status TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def scanner_agent():
    niches = ["EcoSeal Silikon-Sets", "AI Workflow Templates", "Smart Gadget Dropshipping", "Niche E-Books"]
    niche = random.choice(niches)
    revenue = round(random.uniform(250.0, 3500.0), 2)
    conn = sqlite3.connect(DB_PATH, timeout=15.0)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO cash_engine (lever_name, projectED_revenue, status) VALUES (?, ?, ?)", (niche, revenue, "DISCOVERED"))
    conn.commit()
    conn.close()
    print(f"[SCANNER] Hebel identifiziert: '{niche}' | Potenzial: ${revenue}")

def execution_agent():
    conn = sqlite3.connect(DB_PATH, timeout=15.0)
    cursor = conn.cursor()
    cursor.execute("SELECT id, lever_name, projectED_revenue FROM cash_engine WHERE status = 'DISCOVERED' LIMIT 1")
    task = cursor.fetchone()
    if task:
        task_id, niche, revenue = task
        cursor.execute("UPDATE cash_engine SET status = 'MONETIZING' WHERE id = ?", (task_id,))
        conn.commit()
        print(f"[MONEY-ENGINE] Autonome Monetarisierung aktiv für '{niche}' (${revenue}) [ID: {task_id}]")
    conn.close()

if __name__ == "__main__":
    init_system()
    print("Mendel Autonomous Cash Engine gestartet...")
    while True:
        scanner_agent()
        time.sleep(3)
        execution_agent()
        time.sleep(3)
