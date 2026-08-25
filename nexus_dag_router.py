import os, sqlite3, uuid
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI()
DB = "data/nexus_queue.db"
os.makedirs("data", exist_ok=True)
os.makedirs("static", exist_ok=True)

with sqlite3.connect(DB) as c:
    c.execute("CREATE TABLE IF NOT EXISTS transactions (order_id TEXT PRIMARY KEY, product_id TEXT, amount REAL, status TEXT, license_key TEXT)")

class CheckoutPayload(BaseModel):
    product_id: str
    amount_eur: float

@app.post("/api/v1/payment/revolut-checkout")
async def revolut_checkout(payload: CheckoutPayload):
    return {"status": "success", "provider": "revolut", "payment_url": f"https://rev.me/raven0000/{payload.amount_eur}"}

@app.get("/admin", response_class=HTMLResponse)
async def admin():
    with sqlite3.connect(DB) as c:
        rows = c.execute("SELECT * FROM transactions").fetchall()
        rev = c.execute("SELECT SUM(amount) FROM transactions WHERE status='COMPLETED'").fetchone()[0] or 0.0
    h = "".join([f"<tr><td>{r[0]}</td><td>{r[1]}</td><td>€{r[2]}</td><td>{r[3]}</td><td><code>{r[4]}</code></td></tr>" for r in rows])
    return f"<h2>Revenue: €{rev}</h2><table border=1><tr><th>ID</th><th>Product</th><th>Amount</th><th>Status</th><th>License</th></tr>{h}</table>"

@app.get("/api/v1/license/verify/{key}")
async def verify(key: str):
    with sqlite3.connect(DB) as c:
        r = c.execute("SELECT product_id, status FROM transactions WHERE license_key=?", (key,)).fetchone()
    if not r: raise HTTPException(404)
    return {"license_key": key, "product_id": r[0], "status": r[1], "valid": r[1] == "COMPLETED"}

@app.post("/api/v1/payment/revolut-webhook")
async def webhook(req: Request):
    d = await req.json()
    if d.get("event") == "ORDER_COMPLETED":
        oid, pid, amt = d.get("order_id", f"REV-{uuid.uuid4().hex[:8]}"), d.get("product_id", "Kit"), d.get("amount", 99.0)
        lkey = f"MENDEL-{uuid.uuid4().hex[:16].upper()}"
        with sqlite3.connect(DB) as c:
            c.execute("INSERT OR REPLACE INTO transactions VALUES (?, ?, ?, 'COMPLETED', ?)", (oid, pid, amt, lkey))
        return {"status": "processed", "order_id": oid, "license_key": lkey}
    return {"status": "ignored"}

app.mount("/", StaticFiles(directory="static", html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
import smtplib
from email.message import EmailMessage

def send_license_email(to_email: str, license_key: str):
    msg = EmailMessage()
    msg.set_content(f"Dein Lizenzschlüssel für das Mendel Swarm Kit:\n\n{license_key}")
    msg["Subject"] = "Mendel Swarm Kit // Lizenzschlüssel"
    msg["From"] = "system@mendel.local"
    msg["To"] = to_email
    
    # Beispielhafter lokaler Relay / SMTP-Versand
    try:
        with smtplib.SMTP("localhost", 25) as s:
            s.send_message(msg)
    except Exception:
        pass
