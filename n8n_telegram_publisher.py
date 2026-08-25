import json
import requests

N8N_WEBHOOK_URL = "http://localhost:5678/webhook/goldgraeber"

def test_dispatch():
    sample_payload = {
        "id": 999,
        "campaign": "Mendel Autonomous AI Test",
        "post_text": "🚀 Automatisiertes System-Update: Mendel Revenue Pipeline aktiv!\n\nJetzt testen:\nhttps://amzn.to/3XyzMock?tag=sammy21-21",
        "target_link": "https://amzn.to/3XyzMock?tag=sammy21-21",
        "action": "execute_live_revenue"
    }
    try:
        response = requests.post(N8N_WEBHOOK_URL, json=sample_payload, timeout=5)
        print(f"[DISPATCH TEST] Status: {response.status_code}")
        print(f"[DISPATCH TEST] Antwort: {response.text}")
    except Exception as e:
        print(f"[ERROR] Verbindung zu n8n fehlgeschlagen: {e}")

if __name__ == "__main__":
    test_dispatch()
