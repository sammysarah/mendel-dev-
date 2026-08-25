import requests

def trigger_n8n_ingest():
    url = "http://localhost:8000/vault/ingest"
    payload = {
        "signal": "Automated n8n Webhook Asset Triggered via Mendel API",
        "score": 99.9
    }
    response = requests.post(url, json=payload)
    print(f"[WEBHOOK] Status: {response.status_code} | Response: {response.json()}")

if __name__ == "__main__":
    trigger_n8n_ingest()
