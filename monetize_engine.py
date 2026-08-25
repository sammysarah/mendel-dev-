import sqlite3
import os
import stripe
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Mendel Monetization Core")

stripe.api_key = os.getenv("STRIPE_API_KEY", "sk_test_dummy")
DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

class ProductRequest(BaseModel):
    title: str
    amount_cents: int
    success_url: str = "https://example.com/success"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            amount_cents INTEGER,
            payment_link TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

@app.post("/monetize/create-product")
def create_digital_product_checkout(req: ProductRequest):
    init_db()
    try:
        if stripe.api_key == "sk_test_dummy" or not stripe.api_key:
            payment_url = f"https://buy.stripe.com/test_simulated_{abs(hash(req.title))}"
        else:
            product = stripe.Product.create(name=req.title)
            price = stripe.Price.create(
                product=product.id,
                unit_amount=req.amount_cents,
                currency="eur",
            )
            payment_link = stripe.PaymentLink.create(
                line_items=[{"price": price.id, "quantity": 1}],
            )
            payment_url = payment_link.url

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO products (title, amount_cents, payment_link) VALUES (?, ?, ?)",
                       (req.title, req.amount_cents, payment_url))
        conn.commit()
        conn.close()

        return {"status": "success", "title": req.title, "checkout_url": payment_url}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/monetize/products")
def list_products():
    init_db()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, amount_cents, payment_link, created_at FROM products")
    rows = cursor.fetchall()
    conn.close()
    return [{"id": r[0], "title": r[1], "amount_cents": r[2], "payment_link": r[3], "created_at": r[4]} for r in rows]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
