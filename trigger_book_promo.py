import sqlite3

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def trigger_book():
    print("[*] Starte KDP-Marketing- & Audio-Distributions-Pipeline für 'Das Gesicht der Existenz'...")
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO agent_tasks (task_payload, status) VALUES (?, ?)",
        ("kdp-promo: das_gesicht_der_existenz - audio_distribution_sync", "pending")
    )
    conn.commit()
    conn.close()
    
    print("[+] Buch-Automatisierungs-Task erfolgreich in die Warteschlange geschrieben.")

if __name__ == "__main__":
    trigger_book()
