"""Analyze daily November temperature observations."""

import csv
import math
from datetime import date
from statistics import mean


def _parse_row(row):
    """Validate and convert one CSV row."""
    try:
        day = date.fromisoformat(row["date"])
        temp_mean = float(row["temp_mean"])
        temp_max = float(row["temp_max"])
    except (TypeError, ValueError) as error:
        raise ValueError(f"Invalid date or temperature: {row}") from error

    if day.month != 11:
        raise ValueError(f"Expected a November date: {day}")
    if not (math.isfinite(temp_mean) and math.isfinite(temp_max)):
        raise ValueError(f"Non-finite temperature: {day}")
    if temp_mean > temp_max:
        raise ValueError(f"Mean temperature exceeds maximum: {day}")
    return day, temp_mean, temp_max


def analyze_november(csv_file):
    """Return annual summaries from a readable text CSV file."""
    reader = csv.DictReader(csv_file)
    required = {"date", "temp_mean", "temp_max"}
    if not required.issubset(reader.fieldnames or []):
        raise ValueError("Required columns: date, temp_mean, temp_max.")

    groups = {}
    for row in reader:
        day, temp_mean, temp_max = _parse_row(row)
        days = groups.setdefault(day.year, {})
        if day.day in days:
            raise ValueError(f"Duplicate date: {day}")
        days[day.day] = (temp_mean, temp_max)

    if not groups:
        raise ValueError("CSV contains no observations.")

    results = []
    for year, days in sorted(groups.items()):
        if len(days) != 30:
            raise ValueError(f"Incomplete November: {year}")
        results.append(
            {
                "year": year,
                "mean_temperature": mean(value[0] for value in days.values()),
                "warm_days": sum(value[1] >= 25 for value in days.values()),
                "observed_days": len(days),
            }
        )
    return results
