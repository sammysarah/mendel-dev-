import sqlite3
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Mendel Unified API Gateway", version="1.0.0")
DB_PATH = "data/mendel_omniscience.db"

class AssetTrigger(BaseModel):
    signal: str
    score: float

@app.get("/vault/status")
def get_vault_status():
    with sqlite3.connect(DB_PATH, timeout=30.0) as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM master_runner_vault ORDER BY id DESC LIMIT 10;")
        rows = [dict(row) for row in cursor.fetchall()]
    return {"status": "ACTIVE", "recent_assets": rows}

@app.post("/vault/ingest")
def ingest_asset(asset: AssetTrigger):
    with sqlite3.connect(DB_PATH, timeout=30.0) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO master_runner_vault (timestamp, module_name, execution_status, roi_score)
            VALUES (datetime('now'), ?, 'API_INJECTED', ?)
        """, (asset.signal, asset.score))
        conn.commit()
        rec_id = cursor.lastrowid
    return {"id": rec_id, "status": "INGESTED_AND_SECURED"}
