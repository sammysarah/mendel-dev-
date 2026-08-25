path = "mendel_core_stack.py"
with open(path, "r") as f:
    content = f.read()

if "@app.post(\"/tasks/create\")" not in content:
    addition = """
from pydantic import BaseModel

class TaskCreate(BaseModel):
    agent_id: str

@app.post("/tasks/create")
async def create_task(task: TaskCreate):
    conn = sqlite3.connect("/home/sammy/mendel-dev/nexus_queue.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (agent_id, status) VALUES (?, ?)", (task.agent_id, "pending"))
    conn.commit()
    task_id = cursor.lastrowid
    conn.close()
    return {"status": "success", "task_id": task_id, "agent_id": task.agent_id}
"""
    parts = content.split('if __name__ == "__main__":')
    new_content = parts[0] + addition + '\nif __name__ == "__main__":' + parts[1]
    with open(path, "w") as f:
        f.write(new_content)
    print("[+] Task-Erstellungs-API erfolgreich hinzugefügt.")
else:
    print("[*] Task-Erstellungs-API bereits vorhanden.")
