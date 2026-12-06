"""Unit tests for November temperature analysis."""

from io import StringIO

import pytest

from hsinchu_temperature.analysis import analyze_november


def make_csv():
    """Create 30 days of synthetic temperature observations."""
    rows = ["date,temp_mean,temp_max"]
    for day in range(1, 31):
        if day <= 10:
            rows.append(f"2026-11-{day:02d},22,25")
        else:
            rows.append(f"2026-11-{day:02d},19,24")
    return "\n".join(rows)


def test_annual_summary():
    """Check annual mean temperature and warm-day count."""
    result = analyze_november(StringIO(make_csv()))

    assert len(result) == 1
    assert result[0]["year"] == 2026
    assert result[0]["mean_temperature"] == pytest.approx(20.0)
    assert result[0]["warm_days"] == 10
    assert result[0]["observed_days"] == 30


def test_missing_column():
    """Reject CSV files with missing columns."""
    data = StringIO("date,temp_mean\n2026-11-01,22")

    with pytest.raises(ValueError, match="Required columns"):
        analyze_november(data)


def test_invalid_temperature():
    """Reject non-numeric temperatures."""
    data = make_csv().replace(",22,25", ",invalid,25", 1)

    with pytest.raises(ValueError, match="Invalid date or temperature"):
        analyze_november(StringIO(data))


def test_duplicate_date():
    """Reject duplicated observation dates."""
    data = make_csv() + "\n2026-11-01,22,25"

    with pytest.raises(ValueError, match="Duplicate date"):
        analyze_november(StringIO(data))


def test_incomplete_november():
    """Reject incomplete monthly observations."""
    data = make_csv().rsplit("\n", 1)[0]

    with pytest.raises(ValueError, match="Incomplete November"):
        analyze_november(StringIO(data))
