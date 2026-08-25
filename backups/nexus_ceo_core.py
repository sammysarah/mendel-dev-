import asyncio
import logging
import uuid
import os
from enum import Enum
from fastapi import FastAPI, BackgroundTasks, HTTPException, Header
from pydantic import BaseModel

logging.basicConfig(level=logging.INFO, format="%(asctime)s - [GOVERNANCE_CORE] - %(levelname)s - %(message)s")
app = FastAPI(title="Nexus CEO Agent Core mit Governance Guardrails")

# --- RISK TIERS ---
class RiskLevel(str, Enum):
    LOW = "LOW"         # Internal Logging, Data Fetching
    MEDIUM = "MEDIUM"   # Content Generation, Social Posts
    HIGH = "HIGH"       # Financial Actions, Live YouTube Uploads, License Generation

# --- GLOBAL SYSTEM GOVERNANCE STATE ---
SYSTEM_KILL_SWITCH = False
PENDING_APPROVALS = {}

class PipelineJob(BaseModel):
    niche: str
    target_views: int
    risk_level: RiskLevel = RiskLevel.MEDIUM
    requires_financial_action: bool = False

class ApprovalRequest(BaseModel):
    approval_id: str
    approved: bool

# --- AUDIT TRACE LOGGING ---
def log_audit_trace(agent_id: str, action: str, details: dict):
    """Lückenlose Rückverfolgbarkeit aller Agenten-Aktionen"""
    trace_entry = f"[TRACE-{uuid.uuid4().hex[:8]}] Agent: {agent_id} | Action: {action} | Details: {details}"
    logging.info(trace_entry)
    with open("data/audit_trace.log", "a") as f:
        f.write(trace_entry + "\n")

# --- EMERGENCY KILL-SWITCH ENDPOINTS ---
@app.post("/api/v1/governance/kill-switch")
async def toggle_kill_switch(state: bool):
    global SYSTEM_KILL_SWITCH
    SYSTEM_KILL_SWITCH = state
    logging.critical(f"[CIRCUIT BREAKER] System Kill-Switch gesetzt auf: {SYSTEM_KILL_SWITCH}")
    return {"status": "updated", "system_kill_switch": SYSTEM_KILL_SWITCH}

# --- HUMAN-IN-THE-LOOP (HITL) APPROVAL ENDPOINT ---
@app.post("/api/v1/governance/approve")
async def approve_action(approval: ApprovalRequest):
    if approval.approval_id not in PENDING_APPROVALS:
        raise HTTPException(status_code=404, detail="Approval-ID nicht gefunden.")
    
    job_data = PENDING_APPROVALS.pop(approval.approval_id)
    if approval.approved:
        log_audit_trace("HUMAN_OWNER", "APPROVED_HIGH_RISK_ACTION", {"job": job_data})
        # Führe ausstehenden Task asynchron aus
        asyncio.create_task(run_production_pipeline(job_data, approved_by_human=True))
        return {"status": "executed", "message": f"Freigabe erteilt für Job {approval.approval_id}"}
    else:
        log_audit_trace("HUMAN_OWNER", "REJECTED_HIGH_RISK_ACTION", {"job": job_data})
        return {"status": "rejected", "message": f"Job {approval.approval_id} verworfen."}

async def run_production_pipeline(job: PipelineJob, approved_by_human: bool = False):
    if SYSTEM_KILL_SWITCH:
        logging.warning("[BLOCKED] Pipeline-Ausführung verweigert: System befindet sich im Emergency-Lockout.")
        return

    # Guardrail: High Risk / Financial Actions erzwingen Dual-Control
    if (job.risk_level == RiskLevel.HIGH or job.requires_financial_action) and not approved_by_human:
        approval_id = f"APP-{uuid.uuid4().hex[:6]}"
        PENDING_APPROVALS[approval_id] = job
        log_audit_trace("GOVERNANCE_GATE", "HOLD_FOR_APPROVAL", {"approval_id": approval_id, "job": job.dict()})
        logging.warning(f"[HITL GATEKEEPER] High-Risk-Aktion gestoppt! Manuelle Freigabe erforderlich. Approval ID: {approval_id}")
        return

    # Regulärer Ausführungsstrang (Low / Medium Risk oder Human-Approved)
    log_audit_trace("PIPELINE_AGENT", "START_JOB", {"niche": job.niche})
    
    # Task 1: Prompting
    prompt = f"3D animated kids story scene: {job.niche}, high contrast, child-safe"
    log_audit_trace("PROMPT_AGENT", "GENERATE_PROMPT", {"prompt": prompt})
    await asyncio.sleep(1)

    # Task 2: Rendering
    video_path = f"/data/output_{job.niche.replace(' ', '_')}.mp4"
    log_audit_trace("RENDER_AGENT", "RENDER_COMPLETE", {"path": video_path})
    await asyncio.sleep(1)

    # Task 3: Controlled Upload / Distribution
    log_audit_trace("PUBLISH_AGENT", "UPLOAD_COMPLETE", {"status": "Public", "target_views": job.target_views})
