from fastapi import FastAPI, HTTPException
import sqlite3, os
from pydantic import BaseModel

app = FastAPI(title="Mendel Nexus API", version="1.0")
DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

class TaskCreate(BaseModel):
    agent_id: str
    action: str

@app.get("/tasks")
def get_tasks():
    if not os.path.exists(DB_PATH):
        return []
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    tasks = conn.execute("SELECT * FROM tasks ORDER BY id DESC LIMIT 50").fetchall()
    conn.close()
    return [dict(t) for t in tasks]

@app.post("/tasks")
def create_task(task: TaskCreate):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (agent_id, action, status) VALUES (?, ?, 'pending')", (task.agent_id, task.action))
    conn.commit()
    task_id = cursor.lastrowid
    conn.close()
    return {"status": "success", "task_id": task_id}

@app.delete("/tasks")
def clear_tasks():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("DELETE FROM tasks WHERE status != 'running'")
    conn.commit()
    conn.close()
    return {"status": "queue_cleared"}
