from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert "Welcome" in response.json()["message"]

def test_parse_message():
    payload = {
        "text": "INR 5000 debited from your account XXXX1234 on 23-Sep at Amazon. Avl bal: INR 12000."
    }
    response = client.post("/parse/", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["transaction_type"] == "debit"
    assert data["amount"] == 5000
    assert data["merchant"] == "Amazon"
