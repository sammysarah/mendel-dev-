import asyncio
import os
import json
import hashlib
import uuid
from fastapi import FastAPI, BackgroundTasks, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Nexus CEO Core API")
KILL_SWITCH_FILE = "data/SYSTEM_KILL_SWITCH.lock"


class PipelineJob(BaseModel):
    niche: str
    target_views: int
    risk_level: str = "MEDIUM"


def is_system_locked() -> bool:
    return os.path.exists(KILL_SWITCH_FILE)


def get_last_hash() -> str:
    filepath = "data/audit_trace.log"
    if not os.path.exists(filepath) or os.path.getsize(filepath) == 0:
        return "0" * 64
    with open(filepath, "r") as f:
        lines = [line.strip() for line in f if line.strip()]
        if not lines:
            return "0" * 64
        last_entry = json.loads(lines[-1])
        return last_entry.get("entry_hash", "0" * 64)


def log_audit_trace(agent_id: str, action: str) -> dict:
    os.makedirs("data", exist_ok=True)
    prev_hash = get_last_hash()
    event_id = str(uuid.uuid4())
    raw_str = f"{event_id}{agent_id}{action}{prev_hash}"
    entry_hash = hashlib.sha256(raw_str.encode()).hexdigest()

    record = {
        "event_id": event_id,
        "agent_id": agent_id,
        "action": action,
        "prev_hash": prev_hash,
        "entry_hash": entry_hash
    }

    with open("data/audit_trace.log", "a") as f:
        f.write(json.dumps(record) + "\n")

    return record


async def run_pipeline(job: PipelineJob):
    try:
        log_audit_trace("PIPELINE_AGENT", f"START_{job.niche}")
        await asyncio.sleep(0.5)
        log_audit_trace("PUBLISH_AGENT", f"UPLOAD_{job.target_views}")
    except Exception as e:
        print(f"[EXECUTION BLOCKED] {e}")


@app.get("/")
async def root():
    return {"status": "ok", "system": "Nexus CEO Core"}


@app.post("/api/v1/pipeline/run")
async def trigger_pipeline(job: PipelineJob, background_tasks: BackgroundTasks):
    if is_system_locked():
        raise HTTPException(status_code=423, detail="System locked by Kill Switch")
    background_tasks.add_task(run_pipeline, job)
    return {"status": "accepted"}


@app.post("/api/v1/payment/revolut-checkout")
async def revolut_checkout(payload: dict):
    revolut_base = os.getenv("REVOLUT_PAY_LINK", "https://rev.me/raven0000")
    amount = payload.get("amount_eur", 0)
    return {
        "status": "success",
        "provider": "revolut",
        "payment_url": f"{revolut_base}/{amount}"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8050)
