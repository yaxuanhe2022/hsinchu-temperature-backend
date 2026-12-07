

# Hsinchu November Temperature Explorer

A reproducible data analysis application for exploring historical November temperature trends in Hsinchu, Taiwan, developed as the final project for the 3R course.

## 1. Project Member

- Ya Xuan He
- GitHub: [yaxuanhe2022](https://github.com/yaxuanhe2022)

## 2. Motivation and Use Case

Have Novembers in Hsinchu become warmer over the past two decades?

This application allows residents, students, and researchers to explore historical temperature patterns through annual mean temperatures and the number of warm days. The results help users compare recent weather observations with historical conditions.

The analysis is descriptive and does not establish the causes of temperature changes.

## 3. Data Source

- Provider: Central Weather Administration (CWA), Taiwan
- Data platform: [CODiS](https://codis.cwa.gov.tw/StationData)
- Download tool: [Historical Weather Data Downloader](https://mycolab.pp.nchu.edu.tw/historical_weather/)
- Station: Hsinchu (467571)
- Study period: November 2000–2026
- Number of years: 27
- Number of cleaned daily observations: 810

### Data License and Attribution

The original weather observations are provided by the Central Weather Administration. The CWA website's open data declaration permits reuse within its stated scope with appropriate attribution.

Reference: [CWA Open Data Declaration](https://www.cwa.gov.tw/V8/C/information.html)

The original and cleaned historical datasets are not redistributed in this repository. Users can retrieve the observations from the listed sources and reproduce the cleaned dataset using the provided preprocessing script.

The committed sample CSV files contain synthetic data created for software testing.

### Data Preparation

Download daily observations using the following settings:

- Station number: 467571
- Start date: 20000101
- End date: 20261130
- Observation type: Daily

Run the preprocessing script:

```bash
python scripts/prepare_data.py \
  /path/to/raw_weather.csv \
  /tmp/hsinchu_november.csv
```

The script filters November observations, checks temperature validity, verifies date completeness, sorts observations, and exports a standardized CSV containing 810 rows.

## 4. Input and Output

### Input CSV

| Column | Description |
|---|---|
| date | Observation date (YYYY-MM-DD) |
| temp_mean | Daily mean temperature (°C) |
| temp_max | Daily maximum temperature (°C) |

Each year must contain all 30 days of November. Missing columns, invalid temperatures, duplicate dates, and incomplete observations are rejected.

### Output

| Field | Description |
|---|---|
| year | Observation year |
| mean_temperature | Average of daily mean temperatures |
| warm_days | Number of days with maximum temperature ≥ 25°C |
| observed_days | Number of daily observations |

The 25°C threshold is an operational definition selected for this project, rather than an official meteorological classification.

## 5. System Architecture

```text
User Browser
     |
     v
Streamlit Frontend (Port 8501)
     |
     | POST /predict
     v
FastAPI Backend (Port 8000)
     |
     v
analyze_november()
     |
     v
Annual Temperature Summary
```

The CLI and FastAPI endpoints share the same processing function. The frontend only displays results returned by the backend.

## 6. Quick Start with Docker Compose

Requirements:

- Git
- Docker with Docker Compose
- Internet access

```bash
git clone https://github.com/yaxuanhe2022/hsinchu-temperature-backend.git
cd hsinchu-temperature-backend

docker compose up --build -d
docker compose ps
```

Open:

- Frontend: http://localhost:8501
- API documentation: http://localhost:8000/docs

Upload `data/sample_valid.csv` to view annual summaries and charts.

Upload `data/sample_invalid.csv` to verify invalid input handling.

Stop the application:

```bash
docker compose down
```

The frontend is built from the fixed Git tag `v1.0.0`.

## 7. Local Backend Development

Python 3.10 or later is required. Development was performed using Python 3.12, and Docker and CI use Python 3.10.

```bash
python -m venv .venv
source .venv/bin/activate

python -m pip install -r requirements.txt
python -m pip install -e ".[test,dev]"
```

### Command-Line Interface

```bash
hsinchu_temperature --csv data/sample_valid.csv
```

### FastAPI

```bash
python -m uvicorn hsinchu_temperature.api:app --port 8000
```

| Endpoint | Description |
|---|---|
| GET /health | Check backend availability |
| POST /predict | Upload a CSV and return annual summaries |

Invalid input returns HTTP 422 with an explanatory message.

## 8. Docker Hub Release

Backend release: `v0.2.0`

```bash
docker pull yaxuanhe/hsinchu-temperature:0.2.0
```

Run the published image:

```bash
docker run --rm \
  -v "$PWD/data:/data:ro" \
  yaxuanhe/hsinchu-temperature:0.2.0 \
  --csv /data/sample_valid.csv
```

GitHub Actions automatically builds and publishes the Docker image when a version tag is pushed and all prerequisite CI checks pass.

The release workflow targets both linux/amd64 and linux/arm64.

## 9. Testing and Continuous Integration

The backend includes 14 automated tests:

- 7 unit tests
- 7 integration tests, including API tests

Tests cover temperature summaries, input validation, CLI execution, and API responses.

```bash
python -m pytest -v

make test-isort
make test-black
make test-flake8
make test-pylint
make test-docker-lint
```

All 14 tests passed in both the local Python 3.12 environment and the Docker Python 3.10 environment.

GitHub Actions runs automated tests and code quality checks on pushes and pull requests.

## 10. Repeatability, Replicability, and Reproducibility

### Repeatability

Run the same analysis twice in the local environment:

```bash
hsinchu_temperature --csv data/sample_valid.csv > /tmp/result_local_1.json
hsinchu_temperature --csv data/sample_valid.csv > /tmp/result_local_2.json

diff /tmp/result_local_1.json /tmp/result_local_2.json
```

### Replicability

Compare the local result with the published Docker image:

```bash
docker run --rm \
  -v "$PWD/data:/data:ro" \
  yaxuanhe/hsinchu-temperature:0.2.0 \
  --csv /data/sample_valid.csv > /tmp/result_docker.json

diff /tmp/result_local_1.json /tmp/result_docker.json
```

Both comparisons produced no differences, confirming identical outputs for the tested input.

### Reproducibility

The original data source, preprocessing procedure, analysis code, test data, dependencies, and execution instructions are documented.

The preprocessing script was rerun and produced 810 daily observations identical to the previously cleaned dataset.

## 11. Project Links

- [Backend Repository](https://github.com/yaxuanhe2022/hsinchu-temperature-backend)
- [Frontend Repository](https://github.com/yaxuanhe2022/hsinchu-temperature-frontend)
- [Backend Release v0.2.0](https://github.com/yaxuanhe2022/hsinchu-temperature-backend/tree/v0.2.0)
- [Frontend Release v1.0.0](https://github.com/yaxuanhe2022/hsinchu-temperature-frontend/tree/v1.0.0)
- [Docker Hub](https://hub.docker.com/r/yaxuanhe/hsinchu-temperature)
- [GitHub Actions](https://github.com/yaxuanhe2022/hsinchu-temperature-backend/actions)

## 12. Reflection

See `REFLECTION.md` for lessons learned and plans for applying the 3R practices to future research.

## 13. Verification Evidence

The following files document the verification of repeatability and replicability using the same synthetic input dataset.

| Evidence | File |
|---|---|
| First local execution | [local_run_1.json](evidence/local_run_1.json) |
| Second local execution | [local_run_2.json](evidence/local_run_2.json) |
| Docker execution | [docker_run.json](evidence/docker_run.json) |
| Comparison results | [comparison.txt](evidence/comparison.txt) |
| Environment and version information | [environment.txt](evidence/environment.txt) |

Both repeatability and replicability checks passed, with identical outputs across all three executions.

### CI/CD and Release Evidence

- [GitHub Actions](https://github.com/yaxuanhe2022/hsinchu-temperature-backend/actions)
- [Backend Git Tag v0.2.0](https://github.com/yaxuanhe2022/hsinchu-temperature-backend/tree/v0.2.0)
- [Docker Hub Release 0.2.0](https://hub.docker.com/r/yaxuanhe/hsinchu-temperature/tags)
- [Frontend Git Tag v1.0.0](https://github.com/yaxuanhe2022/hsinchu-temperature-frontend/tree/v1.0.0)

### Configuration

The `.env.example` file provides an example backend URL for local frontend development. Local `.env` files are excluded from version control.

Docker Compose configures the internal backend URL directly, so no `.env` file is required to run the application.