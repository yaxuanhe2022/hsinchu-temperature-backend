"""Integration tests for the temperature analysis CLI."""

import json
import subprocess
from pathlib import Path

import pytest

DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def test_valid_csv():
    """Check CLI output for a valid CSV file."""
    result = subprocess.run(
        [
            "hsinchu_temperature",
            "--csv",
            str(DATA_DIR / "sample_valid.csv"),
        ],
        capture_output=True,
        text=True,
        check=True,
    )

    data = json.loads(result.stdout)

    assert len(data) == 2

    assert data[0]["year"] == 2025
    assert data[0]["mean_temperature"] == pytest.approx(19.0)
    assert data[0]["warm_days"] == 0

    assert data[1]["year"] == 2026
    assert data[1]["mean_temperature"] == pytest.approx(20.0)
    assert data[1]["warm_days"] == 10
    assert data[1]["observed_days"] == 30


def test_invalid_csv():
    """Check CLI error handling for an invalid CSV file."""
    result = subprocess.run(
        [
            "hsinchu_temperature",
            "--csv",
            str(DATA_DIR / "sample_invalid.csv"),
        ],
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode != 0
    assert "Required columns" in result.stderr
