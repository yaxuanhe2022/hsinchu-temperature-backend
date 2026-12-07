import argparse
import csv
import logging
import math
from datetime import date
from pathlib import Path

parser = argparse.ArgumentParser(
    description="Prepare Hsinchu November temperature data."
)
parser.add_argument("input", type=Path, help="Raw weather CSV")
parser.add_argument("output", type=Path, help="Cleaned output CSV")

args = parser.parse_args()

INPUT = args.input
OUTPUT = args.output
rows = []

with INPUT.open(encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    reader.fieldnames = [name.lstrip("\ufeff") for name in reader.fieldnames]

    for row in reader:
        day = date.fromisoformat(row["觀測時間(hour)"])

        if day.month != 11 or not 2000 <= day.year <= 2026:
            continue

        temp_mean = float(row["氣溫(℃)"])
        temp_max = float(row["最高氣溫(℃)"])

        if not all(map(math.isfinite, [temp_mean, temp_max])):
            raise ValueError(f"Invalid temperature: {day}")

        if temp_mean > temp_max:
            raise ValueError(f"Invalid temperature: {day}")

        rows.append(
            {
                "date": day.isoformat(),
                "temp_mean": temp_mean,
                "temp_max": temp_max,
            }
        )

# Check data completeness
expected_dates = {
    date(year, 11, day).isoformat()
    for year in range(2000, 2027)
    for day in range(1, 31)
}

actual_dates = {row["date"] for row in rows}

if len(rows) != 810 or actual_dates != expected_dates:
    raise ValueError("Missing or duplicated dates.")

rows.sort(key=lambda row: row["date"])

# Export cleaned data
with OUTPUT.open("w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["date", "temp_mean", "temp_max"],
        lineterminator="\n",
    )
    writer.writeheader()
    writer.writerows(rows)

logging.basicConfig(level=logging.INFO)
logging.info("Saved %s rows.", len(rows))
logging.info("Output: %s", OUTPUT)
