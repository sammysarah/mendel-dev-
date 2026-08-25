import asyncio
import aiosqlite
import httpx
import json

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

async def dispatch_consensus():
    agents = [
        ("Architect_Agent", "system_design", {"schema": "dag_v2"}),
        ("Security_Agent", "mendel_guard_audit", {"strict": True}),
        ("Monetization_Agent", "goldgraeber_scan", {"market": "eco_seal"})
    ]
    
    async with httpx.AsyncClient() as client:
        for agent_id, action, params in agents:
            payload = {"agent_id": agent_id, "action": action, "parameters": params}
            try:
                res = await client.post("http://127.0.0.1:8000/engine/execute", json=payload, timeout=5.0)
                print(f"[+] Council Dispatch [{agent_id}]: {res.json()}")
            except Exception as err:
                print(f"[-] Fehler bei Dispatch von {agent_id}: {err}")

    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute("SELECT id, agent_id, action, status FROM tasks ORDER BY id DESC LIMIT 3") as cursor:
            rows = await cursor.fetchall()
            print("\n[--- Letzte Queue-Einträge ---]")
            for row in rows:
                print(f"ID: {row[0]} | Agent: {row[1]} | Action: {row[2]} | Status: {row[3]}")

if __name__ == "__main__":
    asyncio.run(dispatch_consensus())
