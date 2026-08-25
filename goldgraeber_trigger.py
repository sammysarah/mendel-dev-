import requests
import json

payload = {
    "agent_id": "Monetization_Agent",
    "action": "goldgraeber_scan",
    "parameters": {
        "target": "micro_saas_trends",
        "region": "DE",
        "auto_dispatch": True
    }
}

response = requests.post("http://127.0.0.1:8000/webhook/goldgraeber-task", json=payload)
print(f"[+] Status: {response.status_code} | Antwort: {response.json()}")
