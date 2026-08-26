import sqlite3
from fastapi import FastAPI, Request

app = FastAPI()
DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

@app.post("/webhook/stripe")
async def stripe_webhook(request: Request):
    data = await request.json()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO agent_tasks (task_payload, status) VALUES (?, 'pending')",
        (f"Stripe Payment Received: {data.get('id', 'unknown')}",)
    )
    conn.commit()
    conn.close()
    return {"status": "success", "message": "Webhook processed"}

@app.post("/api/v1/payment/revolut-webhook")
async def revolut_webhook():
    return {"status": "received"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8002)
