import time
import requests

BASE_URL = "http://127.0.0.1:8000"

def run_master_loop():
    print("[Mendel Master] Loop aktiv...")
    while True:
        try:
            # 1. Healthcheck
            res = requests.get(f"{BASE_URL}/")
            
            # 2. Revolut Checkout Erstellung
            pay_payload = {"product_id": "goldgraeber_radar", "amount_eur": 99.0}
            pay_res = requests.post(f"{BASE_URL}/api/v1/payment/revolut-checkout", json=pay_payload)
            payment_data = pay_res.json()
            
            # 3. Webhook simulation / Verarbeitung
            webhook_payload = {"event": "ORDER_COMPLETED", "order_id": f"REV-{int(time.time())}"}
            webhook_res = requests.post(f"{BASE_URL}/api/v1/payment/revolut-webhook", json=webhook_payload)
            
            print(f"[+] Paylink: {payment_data.get('payment_url')} | Webhook: {webhook_res.json().get('status')}")

        except Exception as e:
            print(f"[-] Fehler: {e}")

        time.sleep(30)

if __name__ == "__main__":
    run_master_loop()
