import sqlite3
import os

DB_PATH = "data/mendel.db"
os.makedirs("data", exist_ok=True)
con = sqlite3.connect(DB_PATH)
con.execute("CREATE TABLE IF NOT EXISTS sales_leads (id INTEGER PRIMARY KEY, product TEXT, status TEXT, revenue REAL)")
con.execute("INSERT INTO sales_leads (product, status, revenue) VALUES (?, ?, ?)", ("EcoSeal Silicone Lids", "converted", 29.99))
con.commit()
con.close()
print("[+] Sale successfully logged to SQLite.")
