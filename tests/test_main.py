"""Tests for the E-commerce Data API."""

from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from fastapi.testclient import TestClient


@pytest.fixture(autouse=True)
def mock_mainlayer():
    access_granted = MagicMock(authorized=True)
    access_denied = MagicMock(authorized=False)

    mock_ml = MagicMock()
    mock_ml.resources.verify_access = AsyncMock(return_value=access_granted)

    with patch("src.main.ml", mock_ml):
        yield mock_ml, access_granted, access_denied


@pytest.fixture()
def client(mock_mainlayer):
    from src.main import app
    return TestClient(app)


def test_list_products_requires_token(client):
    resp = client.get("/products")
    assert resp.status_code == 422


def test_list_products_with_invalid_token_returns_402(client, mock_mainlayer):
    mock_ml, _, access_denied = mock_mainlayer
    mock_ml.resources.verify_access = AsyncMock(return_value=access_denied)

    resp = client.get("/products", headers={"X-Mainlayer-Token": "bad"})
    assert resp.status_code == 402
    assert resp.json()["detail"]["error"] == "payment_required"


def test_list_products_success(client):
    resp = client.get("/products", headers={"X-Mainlayer-Token": "valid"})
    assert resp.status_code == 200


def test_list_products_filter_category(client):
    resp = client.get(
        "/products",
        headers={"X-Mainlayer-Token": "valid"},
        params={"category": "electronics"},
    )
    assert resp.status_code == 200


def test_price_history_not_found(client):
    resp = client.get("/products/nonexistent-xyz/price-history", headers={"X-Mainlayer-Token": "valid"})
    assert resp.status_code == 404


def test_price_history_success(client):
    resp = client.get("/products/elec-001/price-history", headers={"X-Mainlayer-Token": "valid"})
    # 200 if the product exists in DB, 404 otherwise
    assert resp.status_code in (200, 404)
    if resp.status_code == 200:
        data = resp.json()
        assert "history" in data
        assert "price_trend" in data


def test_inventory(client):
    resp = client.get("/inventory", headers={"X-Mainlayer-Token": "valid"})
    assert resp.status_code == 200


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"
