import requests

def run_n8n_webhook(workflow_name: str, payload: dict):
    url = f"http://127.0.0.1:5678/webhook/{workflow_name}"
    try:
        response = requests.post(url, json=payload, timeout=5)
        return {"status": response.status_code, "response": response.json()}
    except Exception as e:
        return {"status": "error", "details": str(e)}

if __name__ == "__main__":
    print("[+] Mendel Toolset geladen: n8n-Webhook-Bridge aktiv.")
