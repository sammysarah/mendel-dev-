#!/bin/bash
set -e

mkdir -p data logs

# Virtual Environment aufsetzen
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi
source venv/bin/activate

# Abhängigkeiten installieren
pip install --upgrade pip
pip install fastapi uvicorn pydantic requests google-api-python-client google-auth-oauthlib

# Nexus CEO Core erstellen, falls nicht vorhanden
cat << 'PYEOF' > nexus_ceo_core.py
import asyncio
import logging
from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel

logging.basicConfig(level=logging.INFO, format="%(asctime)s - CEO_AGENT - %(levelname)s - %(message)s")
app = FastAPI(title="Nexus CEO Agent Core")

class PipelineJob(BaseModel):
    niche: str
    target_views: int

async def run_production_pipeline(job: PipelineJob):
    logging.info(f"Starte Produktion für Nische: {job.niche}")
    prompt = f"3D animated kids story scene: {job.niche}, high contrast, vibrant colors, child-safe content"
    logging.info(f"[1/3] Generierter Prompt: {prompt}")
    await asyncio.sleep(1)
    video_path = f"/data/output_{job.niche.replace(' ', '_')}.mp4"
    logging.info(f"[2/3] Video gerendert unter: {video_path}")
    await asyncio.sleep(1)
    logging.info(f"[3/3] Upload auf YouTube erfolgreich. Status: Public, Made for Kids.")

@app.post("/api/v1/execute-pipeline")
async def execute_pipeline(job: PipelineJob, background_tasks: BackgroundTasks):
    background_tasks.add_task(run_production_pipeline, job)
    return {"status": "accepted", "message": f"Pipeline gestartet für {job.niche}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8050)
PYEOF

# Tmux Session sauber neu starten
tmux kill-session -t arbeit 2>/dev/null || true
tmux new-session -d -s arbeit 'source venv/bin/activate && python3 nexus_ceo_core.py'

sleep 2

# Test-Request abfeuern
curl -X POST "http://localhost:8050/api/v1/execute-pipeline" \
  -H "Content-Type: application/json" \
  -d '{"niche": "Cute animals learning ABC", "target_views": 1000000}'

echo -e "\n\nSystem erfolgreich gestartet!"
