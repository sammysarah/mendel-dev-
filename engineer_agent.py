import requests
import sys

BASE_URL = "http://127.0.0.1:8000"

def verify_system():
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=2)
        return response.status_code == 200 and response.json().get("status") == "ok"
    except requests.RequestException:
        return False

def execute_task(agent_id, action, params):
    payload = {"agent_id": agent_id, "action": action, "parameters": params}
    print(f"[*] Initiiere Task über Router: {action}")
    
    try:
        response = requests.post(f"{BASE_URL}/engine/execute", json=payload, timeout=5)
        response.raise_for_status()
        print(f"[+] Task bestätigt:\n{response.json()}")
    except requests.RequestException as e:
        print(f"[-] Fehler bei der API-Übergabe: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if not verify_system():
        print("[-] Nexus Guard offline. Abbruch.")
        sys.exit(1)
        
    print("[+] Nexus Guard online. Starte Engineer Agent.")
    execute_task("engineer_alpha", "system_scan", {"target": "local_db"})
