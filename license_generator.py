import sqlite3
import uuid
import hashlib

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def init_license_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS licenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            license_key TEXT,
            product_title TEXT,
            status TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def generate_license(product_title: str):
    init_license_db()
    raw_key = f"MENDEL-{uuid.uuid4().hex.upper()}"
    hashed_key = hashlib.sha256(raw_key.encode()).hexdigest()[:32]
    formatted_key = f"MENDEL-{hashed_key[:8]}-{hashed_key[8:16]}-{hashed_key[16:24]}-{hashed_key[24:]}"
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO licenses (license_key, product_title, status) VALUES (?, ?, ?)",
                   (formatted_key, product_title, "active"))
    conn.commit()
    conn.close()
    
    print(f"[+] Lizenzschlüssel generiert für {product_title}:")
    print(f"    Key: {formatted_key}")
    return formatted_key

if __name__ == "__main__":
    generate_license("Mendel Advanced Multi-Agent Swarm Kit")
