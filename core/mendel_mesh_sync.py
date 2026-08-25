import sqlite3
import asyncio
from datetime import datetime

class MendelMeshSync:
    def __init__(self, db_path: str = "data/mendel_omniscience.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self) -> None:
        with sqlite3.connect(self.db_path, timeout=30.0) as conn:
            conn.execute("PRAGMA journal_mode=WAL;")
            conn.execute("""
                CREATE TABLE IF NOT EXISTS mesh_sync_vault (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT,
                    node_origin TEXT,
                    sync_payload TEXT,
                    mesh_status TEXT
                )
            """)
            conn.commit()

    async def broadcast_asset(self, node_id: str, payload: str) -> int:
        def _write():
            with sqlite3.connect(self.db_path, timeout=30.0) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO mesh_sync_vault (timestamp, node_origin, sync_payload, mesh_status)
                    VALUES (?, ?, ?, ?)
                """, (datetime.utcnow().isoformat(), node_id, payload, "MESH_SYNCHRONIZED"))
                conn.commit()
                return cursor.lastrowid
        return await asyncio.to_thread(_write)

    async def run_sync_cycle(self) -> None:
        nodes = [
            ("iPhone-13-iSH", "Asset_Sync_Mobile_Payload_v1"),
            ("Chromebook-Crostini", "Asset_Sync_Core_Engine_v1")
        ]
        for node, payload in nodes:
            rec_id = await self.broadcast_asset(node, payload)
            print(f"[MESH SYNC] Node '{node}' broadcasted payload -> ID #{rec_id}")

if __name__ == "__main__":
    sync_engine = MendelMeshSync()
    asyncio.run(sync_engine.run_sync_cycle())
