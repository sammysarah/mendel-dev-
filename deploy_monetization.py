import sqlite3

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def deploy_funnel():
    print("[*] Initialisiere automatisierten Micro-Nischen-Trichter...")
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO agent_tasks (task_payload, status) VALUES (?, ?)",
        ("monetization: deploy automated high-margin micro-funnel with active checkout webhooks", "pending")
    )
    conn.commit()
    conn.close()
    
    print("[+] Monetarisierungs-Task erfolgreich in die SQLite-Warteschlange geschrieben.")

if __name__ == "__main__":
    deploy_funnel()
