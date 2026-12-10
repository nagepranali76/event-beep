"""HTTP API for the fresher job feed.

Run:  uvicorn jobfeed.api:app --reload
Try:  GET /jobs?city=Pune&q=analyst
"""
from typing import Optional

from fastapi import FastAPI, Query

from jobfeed.feed import load, search

app = FastAPI(title="Fresher Job Feed")

JOBS = load()


@app.get("/jobs")
def get_jobs(
    city: Optional[str] = Query(None, description="City, e.g. Pune or bangalore (aliases and case are handled)"),
    q: Optional[str] = Query(None, description="Text the job title must contain, case-insensitive"),
    fresher_only: bool = Query(True, description="Only posts that accept 0-1 years of experience"),
):
    """Matching posts as a JSON list, newest first."""
    return search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
