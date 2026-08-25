import hashlib
import hmac
import json
import os
import sys
import time
import requests

WEBHOOK_URL = os.getenv("AUDIT_WEBHOOK_URL", "http://localhost:5678/webhook/audit-alert")
SHARED_SECRET = os.getenv("AUDIT_WEBHOOK_SECRET", "mendel_core_super_secret_key_change_me").encode('utf-8')
KILL_SWITCH_FILE = "data/SYSTEM_KILL_SWITCH.lock"

def trigger_local_kill_switch(reason: str):
    """Garantierte lokale Sperrung - unabhängig von n8n/Netzwerk."""
    os.makedirs("data", exist_ok=True)
    with open(KILL_SWITCH_FILE, "w") as f:
        f.write(f"SYSTEM_LOCKED | Reason: {reason} | Timestamp: {time.time()}\n")
    print(f"[CRITICAL] KILL_SWITCH AKTIVIERT! Lokale Datei {KILL_SWITCH_FILE} geschrieben.")

def send_signed_n8n_alert(reason: str, line_num: int):
    """Sendet HMAC-SHA256 signierten Payload an n8n zur Replay-sicheren Auswertung."""
    timestamp = str(int(time.time()))
    payload_data = {
        "event": "AUDIT_TAMPER_DETECTED",
        "severity": "CRITICAL",
        "line": line_num,
        "reason": reason,
        "timestamp": timestamp
    }
    
    # Raw Body für präzise Signaturberechnung
    raw_body = json.dumps(payload_data, sort_keys=True, separators=(',', ':')).encode('utf-8')
    
    # Signature: HMAC-SHA256 über timestamp + raw_body
    signature_payload = timestamp.encode('utf-8') + b"." + raw_body
    signature = hmac.new(SHARED_SECRET, signature_payload, hashlib.sha256).hexdigest()

    headers = {
        "Content-Type": "application/json",
        "X-Audit-Signature": f"sha256={signature}",
        "X-Audit-Timestamp": timestamp
    }

    try:
        resp = requests.post(WEBHOOK_URL, data=raw_body, headers=headers, timeout=3)
        print(f"[ALERT] n8n-Webhook benachrichtigt. Status: {resp.status_code}")
    except Exception as e:
        print(f"[ALERT WARNING] Webhook nicht erreichbar: {e}. Fail-Closed bleibt aktiv.")

def verify():
    filepath = "data/audit_trace.log"
    
    # Prüfe ob Kill Switch bereits aktiv
    if os.path.exists(KILL_SWITCH_FILE):
        print("[CRITICAL] Governance-Check abgebrochen: System befindet sich im KILL_SWITCH Zustand.")
        sys.exit(1)

    if not os.path.exists(filepath):
        print("[FAIL] Log-Datei nicht vorhanden.")
        return False

    prev_hash = "0" * 64
    valid = 0

    with open(filepath, "r") as f:
        for i, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue

            parts = line.split("|")
            if len(parts) != 6:
                reason = f"Struktur-Fehler in Zeile {i}"
                print(f"[CORRUPT] {reason}")
                trigger_local_kill_switch(reason)
                send_signed_n8n_alert(reason, i)
                sys.exit(1)

            logged_prev, entry_id, agent_id, action, details_json, logged_hash = parts

            if logged_prev != prev_hash:
                reason = f"PrevHash-Mismatch in Zeile {i}"
                print(f"[MANIPULATION] {reason}!")
                trigger_local_kill_switch(reason)
                send_signed_n8n_alert(reason, i)
                sys.exit(1)

            payload = f"{prev_hash}|{entry_id}|{agent_id}|{action}|{details_json}"
            computed_hash = hashlib.sha256(payload.encode('utf-8')).hexdigest()

            if computed_hash != logged_hash:
                reason = f"Hash-Mismatch in Zeile {i}"
                print(f"[MANIPULATION] {reason}!")
                trigger_local_kill_switch(reason)
                send_signed_n8n_alert(reason, i)
                sys.exit(1)

            prev_hash = logged_hash
            valid += 1

    print(f"[VALID] Hash-Chain intakt! {valid} Blöcke erfolgreich verifiziert.")
    return True

if __name__ == "__main__":
    verify()
