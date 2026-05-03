from fastapi.testclient import TestClient
from main import app
client = TestClient(app)
def test_create_transaction_success():
    payload = {
        "manager": "ivan",
        "amount": 500.0
    }
    response = client.post("/transactions", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["manager"] == "ivan"
    assert data["amount"] == 500.0
    assert "id" in data