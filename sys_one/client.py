"""HTTP client for the /v1/systemone endpoint."""

import time

import requests

from .analysis import Analysis
from .config import ENDPOINT, MODEL, REQUEST_TIMEOUT_SECONDS
from .questions import QUESTIONS


def analyze(report: str) -> Analysis:
    start = time.perf_counter()
    response = requests.post(
        ENDPOINT,
        json={
            "model": MODEL,
            "state": {"incident_report": report},
            "questions": QUESTIONS,
        },
        timeout=REQUEST_TIMEOUT_SECONDS,
    )
    elapsed = time.perf_counter() - start
    response.raise_for_status()
    return Analysis(result=response.json(), elapsed_seconds=elapsed)
