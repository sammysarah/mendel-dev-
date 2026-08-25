import asyncio
import os
import sqlite3
from datetime import datetime, timezone
import importlib.util

class MendelMasterRunner:
    def __init__(self, db_path: str = "data/mendel_omniscience.db", tool_dir: str = "lucrative_tools"):
        self.db_path = db_path
        self.tool_dir = tool_dir
        os.makedirs(self.tool_dir, exist_ok=True)
        self._init_db()

    def _init_db(self) -> None:
        with sqlite3.connect(self.db_path, timeout=30.0) as conn:
            conn.execute("PRAGMA journal_mode=WAL;")
            conn.execute("""
                CREATE TABLE IF NOT EXISTS master_runner_vault (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT,
                    module_name TEXT,
                    execution_status TEXT,
                    roi_score REAL
                )
            """)
            conn.commit()

    async def execute_all(self) -> None:
        if not os.path.exists(self.tool_dir):
            print("[!] No lucrative tools directory found.")
            return

        files = [f for f in os.listdir(self.tool_dir) if f.endswith(".py")]
        for f in files:
            path = os.path.join(self.tool_dir, f)
            try:
                spec = importlib.util.spec_from_file_location("dynamic_module", path)
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                status = "SUCCESS"
            except Exception as e:
                status = f"ERROR: {str(e)}"

            def _write():
                with sqlite3.connect(self.db_path, timeout=30.0) as conn:
                    cursor = conn.cursor()
                    cursor.execute("""
                        INSERT INTO master_runner_vault (timestamp, module_name, execution_status, roi_score)
                        VALUES (?, ?, ?, ?)
                    """, (datetime.now(timezone.utc).isoformat(), f, status, 99.9))
                    conn.commit()
                    return cursor.lastrowid

            rec_id = await asyncio.to_thread(_write)
            print(f"[MASTER RUNNER] Executed Asset #{rec_id} | File: {f} | Status: {status}")

if __name__ == "__main__":
    runner = MendelMasterRunner()
    asyncio.run(runner.execute_all())
