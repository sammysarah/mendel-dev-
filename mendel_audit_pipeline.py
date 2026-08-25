import requests
import json

def trigger_audit():
    url = "http://127.0.0.1:8000/engine/execute"
    payload = {
        "agent_id": "Security_Agent",
        "action": "mendel_guard_audit",
        "parameters": {
            "repository": "sammysarah/mendel-dev",
            "deep_scan": True
        }
    }
    try:
        response = requests.post(url, json=payload, timeout=5)
        print(f"[+] Audit Dispatch erfolgreich! Status: {response.status_code}")
        print(f"[+] Antwort: {response.json()}")
    except Exception as e:
        print(f"[-] Verbindung fehlerhaft: {e}")

if __name__ == "__main__":
    trigger_audit()
