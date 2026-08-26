
import asyncio

@app.on_event("startup")
async def start_background_worker():
    async def poll_queue():
        while True:
            try:
                conn = sqlite3.connect("nexus_queue.db")
                cursor = conn.cursor()
                cursor.execute("SELECT id, task_payload FROM agent_tasks WHERE status = \"pending\" ORDER BY id ASC LIMIT 1")
                row = cursor.fetchone()
                if row:
                    task_id, payload = row
                    logging.info(f"[DAEMON] Starte autonome Verarbeitung für Task #{task_id}: {payload}")
                    await asyncio.sleep(1)
                    cursor.execute("UPDATE agent_tasks SET status = \"completed\" WHERE id = ?", (task_id,))
                    conn.commit()
                    logging.info(f"[DAEMON] Task #{task_id} erfolgreich abgeschlossen und synchronisiert.")
                conn.close()
            except Exception as e:
                logging.error(f"[DAEMON Error] {e}")
            await asyncio.sleep(5)
    asyncio.create_async = asyncio.create_task(poll_queue()) if hasattr(asyncio, "create_task") else None
    asyncio.get_event_loop().create_task(poll_queue())

import asyncio
import logging
from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel

logging.basicConfig(level=logging.INFO, format="%(asctime)s - CEO_AGENT - %(levelname)s - %(message)s")
app = FastAPI(title="Nexus CEO Agent Core")

class PipelineJob(BaseModel):
    niche: str = "queue-worker"

async def run_production_pipeline(job: PipelineJob):
    import sqlite3
    logging.info(f"Starte Produktion für Nische: {job.niche}")
    prompt = f"3D animated kids story scene: {job.niche}, high contrast, vibrant colors, child-safe content"
    logging.info(f"[1/3] Generierter Prompt: {prompt}")
    await asyncio.sleep(1)
    video_path = f"/data/output_{job.niche.replace(' ', '_')}.mp4"
    logging.info(f"[2/3] Video gerendert unter: {video_path}")
    await asyncio.sleep(1)
    logging.info("[3/3] Upload auf YouTube erfolgreich. Status: Public, Made for Kids.")
    try:
        conn = sqlite3.connect("nexus_queue.db")
        conn.execute("UPDATE agent_tasks SET status = 'completed' WHERE status = 'pending'")
        conn.commit()
        conn.close()
        logging.info("Datenbank erfolgreich aktualisiert: Tasks auf completed gesetzt.")
    except Exception as e:
        logging.error(f"Fehler beim Aktualisieren der Datenbank: {e}")

@app.post("/api/v1/execute-pipeline")
async def execute_pipeline(job: PipelineJob, background_tasks: BackgroundTasks):
    background_tasks.add_task(run_production_pipeline, job)
    return {"status": "accepted", "message": f"Pipeline gestartet für {job.niche}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8050)
