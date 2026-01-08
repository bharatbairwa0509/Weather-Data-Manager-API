import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_weather(monkeypatch):
    # Mock external API call
    def mock_fetch_weather(city: str):
        return {
            "temperature": 25,
            "description": "clear sky"
        }

    # Apply mock
    monkeypatch.setattr(
        "app.routes.fetch_weather",
        mock_fetch_weather
    )

    response = client.post(
        "/weather",
        json={"city": "London"}
    )

    assert response.status_code == 201

    data = response.json()
    assert data["city"] == "London"
    assert data["temperature"] == 25
    assert data["description"] == "clear sky"
