import sqlite3

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def trigger_swarm():
    print("[*] Initialisiere Multi-Agenten-Konsens-Protokoll (Gemini/Claude/DeepSeek)...")
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO agent_tasks (task_payload, status) VALUES (?, ?)",
        ("swarm-consensus: refactor mendel-dev core architecture and optimize async queues", "pending")
    )
    conn.commit()
    conn.close()
    
    print("[+] Swarm-Refaktorisierungs-Task erfolgreich in die Warteschlange geschrieben.")

if __name__ == "__main__":
    trigger_swarm()
