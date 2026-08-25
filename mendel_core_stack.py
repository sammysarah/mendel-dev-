from whatsapp_notifier import send_whatsapp
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
import sqlite3
import uuid
import hashlib

app = FastAPI()

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

@app.get("/revenue/stats")
def revenue_stats():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(amount_cents) FROM revenue WHERE status = 'paid'")
    total = cursor.fetchone()[0] or 0
    cursor.execute("SELECT COUNT(*) FROM products")
    products_count = cursor.fetchone()[0]
    conn.close()
    return {"total_revenue_eur": total / 100.0, "active_products": products_count, "status": "autonomous_active"}

@app.post("/webhook/stripe")
async def stripe_webhook(request: Request):
    data = await request.json()
    product_title = data.get("product_title", "Mendel Default Kit")
    amount_cents = data.get("amount_cents", 2900)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO revenue (amount_cents, currency, status) VALUES (?, ?, ?)",
                   (amount_cents, "EUR", "paid"))
    
    raw_key = f"MENDEL-{uuid.uuid4().hex.upper()}"
    hashed_key = hashlib.sha256(raw_key.encode()).hexdigest()[:32]
    formatted_key = f"MENDEL-{hashed_key[:8]}-{hashed_key[8:16]}-{hashed_key[16:24]}-{hashed_key[24:]}"
    
    cursor.execute("INSERT INTO licenses (license_key, product_title, status) VALUES (?, ?, ?)",
                   (formatted_key, product_title, "active"))
    conn.commit()
    send_whatsapp(f"[Mendel] Neuer Verkauf! {product_title} für {amount_cents/100.0:.2f} EUR. Lizenz: {formatted_key}")
    conn.close()
    
    return {"status": "success", "license_key": formatted_key, "amount_credited_eur": amount_cents / 100.0}

@app.get("/dashboard", response_class=HTMLResponse)
def web_dashboard():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT SUM(amount_cents) FROM revenue WHERE status = 'paid'")
    total_revenue = (cursor.fetchone()[0] or 0) / 100.0
    
    cursor.execute("SELECT COUNT(*) FROM products")
    products_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM licenses")
    licenses_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT product_title, license_key, created_at FROM licenses ORDER BY id DESC LIMIT 5")
    recent_licenses = cursor.fetchall()
    conn.close()
    
    licenses_html = "".join([f"<li><b>{r[0]}</b>: <code>{r[1]}</code> ({r[2]})</li>" for r in recent_licenses])
    
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Mendel Autonomous Command Center</title>
        <meta http-equiv="refresh" content="10">
        <style>
            body {{ background: #0f172a; color: #f8fafc; font-family: monospace; padding: 40px; }}
            .card {{ background: #1e293b; padding: 20px; border-radius: 8px; margin-bottom: 20px; border: 1px solid #334155; }}
            h1 {{ color: #38bdf8; }}
            .metric {{ font-size: 24px; color: #4ade80; }}
            ul {{ padding-left: 20px; }}
        </style>
    </head>
    <body>
        <h1>Mendel Autonomous Command Center</h1>
        <div class="card">
            <h3>System Status</h3>
            <p>Status: <span style="color: #4ade80;">ACTIVE (Autonomous)</span></p>
            <p>Gesamtumsatz: <span class="metric">{total_revenue:.2f} EUR</span></p>
            <p>Aktive Produkte: <b>{products_count}</b></p>
            <p>Ausgestellte Lizenzen: <b>{licenses_count}</b></p>
        </div>
        <div class="card">
            <h3>Letzte Lizenzen</h3>
            <ul>{licenses_html}</ul>
        </div>
    </body>
    </html>
    """
    return html_content

@app.post("/webhook/n8n")
async def n8n_webhook(request: Request):
    data = await request.json()
    action = data.get("action", "sync")
    payload = data.get("payload", {})
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO agent_tasks (task_payload, status) VALUES (?, ?)", 
                   (f"n8n-sync: {action} - {str(payload)}", "pending"))
    conn.commit()
    conn.close()
    
    return {"status": "received", "action": action, "queue_status": "queued"}

@app.post("/pipeline/run")
async def pipeline_run(request: Request):
    data = await request.json()
    return {"status": "success", "received": data}
