# tests/test_api.py
import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_predict_country(client):
    res = client.get('/predict?country=India')
    assert res.status_code == 200
    assert "prediction" in res.json

def test_predict_all(client):
    res = client.get('/predict?country=all')
    assert res.status_code == 200
    assert "prediction" in res.json

def test_predict_no_country(client):
    res = client.get('/predict')
    assert res.status_code == 400
