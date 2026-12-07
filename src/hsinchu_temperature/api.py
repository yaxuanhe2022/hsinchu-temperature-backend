"""API endpoints for November temperature analysis."""

from io import StringIO
from typing import Annotated

from fastapi import FastAPI, File, HTTPException, UploadFile

from hsinchu_temperature.analysis import analyze_november

app = FastAPI(title="Hsinchu November Temperature API")


@app.get("/health")
def health():
    """Check whether the API is running."""
    return {"status": "ok"}


@app.post("/predict")
def predict(file: Annotated[UploadFile, File()]):
    """Analyze an uploaded CSV file."""
    try:
        content = file.file.read().decode("utf-8-sig")
        return analyze_november(StringIO(content))
    except UnicodeDecodeError as error:
        raise HTTPException(
            status_code=422,
            detail="CSV must use UTF-8 encoding.",
        ) from error
    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error),
        ) from error
