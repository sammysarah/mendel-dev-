import time
import requests

def run_bridge_loop():
    url = "http://localhost:8000/vault/ingest"
    signals = [
        ("Automated Trend Scraper: EcoSeal Product Opportunity", 99.8),
        ("GitHub Commit Hook: sammysarah/mendel-dev Synchronized", 99.5)
    ]
    for sig, score in signals:
        payload = {"signal": sig, "score": score}
        try:
            response = requests.post(url, json=payload, timeout=5)
            print(f"[n8n BRIDGE] Ingested -> {sig} | Response: {response.json()}")
        except Exception as e:
            print(f"[!] Connection error: {e}")
        time.sleep(1)

if __name__ == "__main__":
    run_bridge_loop()
