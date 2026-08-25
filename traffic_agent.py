import sqlite3

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def generate_campaigns():
    print("=== MENDEL AUTONOMOUS TRAFFIC & ACQUISITION ===")
    campaigns = [
        ("Developer Community Outreach", "Target: Python/FastAPI developers. Pitch: Automate your microservices with Mendel Swarm Kit."),
        ("Author & Reader Funnel", "Target: Sci-Fi & Philosophy readers. Pitch: Discover 'Das Gesicht der Existenz'.")
    ]
    for name, desc in campaigns:
        print(f"[ Campaign ] {name}")
        print(f"  -> Strategy: {desc}")
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO agent_tasks (task_payload, status) VALUES ('Execute traffic acquisition sweep', 'pending')")
    conn.commit()
    conn.close()
    print("[+] Traffic-Kampagne eingereiht und aktiv.")

if __name__ == "__main__":
    generate_campaigns()
