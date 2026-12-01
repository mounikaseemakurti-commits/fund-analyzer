import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert "version" in data

def test_funds_lookup_endpoint():
    response = client.get("/api/v1/funds/122639")
    assert response.status_code == 200
    data = response.json()
    assert data["scheme_id"] == "122639"
    assert "Parag Parikh" in data["scheme_name"]

def test_portfolio_analyze_endpoint():
    payload = {
        "investor_profile": {
            "investor_id": "inv_test",
            "age": 32,
            "risk_profile": "AGGRESSIVE",
            "investment_goal": "WEALTH_CREATION",
            "investment_horizon_years": 10
        },
        "holdings": [
            {
                "scheme_name": "Parag Parikh Flexi Cap Fund",
                "scheme_id": "122639",
                "invested_amount": 100000.0
            },
            {
                "scheme_name": "HDFC Top 100 Fund",
                "scheme_id": "119063",
                "invested_amount": 50000.0
            }
        ]
    }
    response = client.post("/api/v1/portfolio/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "request_id" in data
    assert data["portfolio_summary"]["number_of_funds"] == 2
    assert len(data["insights"]) >= 1
    assert "analytics" in data
