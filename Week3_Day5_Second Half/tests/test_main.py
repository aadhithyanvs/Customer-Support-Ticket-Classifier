from fastapi.testclient import TestClient
from api.main import app


def test_health_endpoint():
    with TestClient(app) as client:
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"
        assert response.json()["models_loaded"] is True


def test_predict_returns_required_fields():
    with TestClient(app) as client:
        response = client.post("/predict", json={"text": "I was charged twice"})
        assert response.status_code == 200
        body = response.json()
        assert set(body) == {"category", "priority", "confidence"}
        assert isinstance(body["category"], str)
        assert isinstance(body["priority"], str)
        assert 0 <= body["confidence"] <= 1


def test_predict_rejects_empty_text():
    with TestClient(app) as client:
        response = client.post("/predict", json={"text": ""})
        assert response.status_code == 422


def test_predict_rejects_whitespace_text():
    with TestClient(app) as client:
        response = client.post("/predict", json={"text": "   "})
        assert response.status_code == 422


def test_batch_prediction():
    with TestClient(app) as client:
        response = client.post("/predict-batch", json={"tickets": [
            {"text": "I was charged twice"},
            {"text": "My package has not arrived"}
        ]})
        assert response.status_code == 200
        assert len(response.json()["predictions"]) == 2
