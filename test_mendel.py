import requests

base = "http://localhost:8000"

def test_flow():
    # 1. Checkout
    res = requests.post(f"{base}/api/v1/payment/revolut-checkout", json={"product_id": "Test", "amount_eur": 99.0})
    assert res.status_code == 200
    print("Checkout OK:", res.json())

    # 2. Webhook
    res = requests.post(f"{base}/api/v1/payment/revolut-webhook", json={"event": "ORDER_COMPLETED", "order_id": "PYTEST-01", "product_id": "Test", "amount": 99.0})
    assert res.status_code == 200
    data = res.json()
    print("Webhook OK:", data)
    
    # 3. Verify License
    key = data["license_key"]
    res = requests.get(f"{base}/api/v1/license/verify/{key}")
    assert res.status_code == 200
    print("Verify OK:", res.json())

if __name__ == "__main__":
    test_flow()
