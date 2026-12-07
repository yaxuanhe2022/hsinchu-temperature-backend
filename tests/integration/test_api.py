"""Integration tests for the temperature analysis API."""

from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from hsinchu_temperature.api import app

client = TestClient(app)
DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def test_health():
    """Check the health endpoint."""
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict_valid_csv():
    """Check API results for a valid CSV."""
    with (DATA_DIR / "sample_valid.csv").open("rb") as file:
        response = client.post(
            "/predict",
            files={"file": ("sample_valid.csv", file, "text/csv")},
        )

    assert response.status_code == 200

    data = response.json()
    assert len(data) == 2
    assert data[0]["year"] == 2025
    assert data[0]["mean_temperature"] == pytest.approx(19.0)
    assert data[0]["warm_days"] == 0
    assert data[1]["year"] == 2026
    assert data[1]["mean_temperature"] == pytest.approx(20.0)
    assert data[1]["warm_days"] == 10
    assert data[1]["observed_days"] == 30


def test_predict_invalid_csv():
    """Check API error handling for an invalid CSV."""
    with (DATA_DIR / "sample_invalid.csv").open("rb") as file:
        response = client.post(
            "/predict",
            files={"file": ("sample_invalid.csv", file, "text/csv")},
        )

    assert response.status_code == 422
    assert "Required columns" in response.json()["detail"]
