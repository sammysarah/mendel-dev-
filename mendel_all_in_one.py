import asyncio
import httpx
import sqlite3
import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("MendelAllInOne")

DB_PATH = Path("mendel_state.db")

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source TEXT NOT NULL,
                amount REAL NOT NULL,
                currency TEXT DEFAULT 'EUR',
                status TEXT DEFAULT 'received',
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()

async def poll_revolut():
    logger.info("Prüfe Revolut API auf Zahlungseingänge...")
    return []

async def poll_paypal():
    logger.info("Prüfe PayPal API auf Zahlungseingänge...")
    return []

async def all_in_one_loop():
    init_db()
    while True:
        logger.info("Starte All-in-One Überwachungs-Zyklus...")
        await poll_revolut()
        await poll_paypal()
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.execute("SELECT COUNT(*) FROM transactions;")
            count = cursor.fetchone()[0]
            logger.info(f"Aktuelle Transaktionen in der Datenbank: {count}")
        await asyncio.sleep(30)

if __name__ == "__main__":
    asyncio.run(all_in_one_loop())
