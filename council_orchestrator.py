import asyncio
import aiosqlite
import httpx
import json

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

async def run_council_node(agent_id: str, action: str, parameters: dict):
    payload = {
        "agent_id": agent_id,
        "action": action,
        "parameters": parameters
    }
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post("http://127.0.0.1:8000/engine/execute", json=payload, timeout=5.0)
            print(f"[{agent_id}] Status: {response.status_code} | Antwort: {response.json()}")
        except Exception as e:
            print(f"[{agent_id}] Fehler: {e}")

async def main():
    print("[*] Starte Council-Agenten-Konsens...")
    await run_council_node("Architect_Agent", "validate_dag", {"level": "high"})
    await run_council_node("Execution_Agent", "deploy_modules", {"env": "production"})

if __name__ == "__main__":
    asyncio.run(main())
