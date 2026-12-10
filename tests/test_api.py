import pytest

pytest.importorskip("fastapi")
from fastapi.testclient import TestClient

from jobfeed.api import app

client = TestClient(app)

def test_jobs_endpoint_filters_and_sorts_newest_first():
    r = client.get("/jobs", params={"city": "Pune", "q": "analyst"})
    assert r.status_code == 200
    jobs = r.json()
    assert isinstance(jobs, list) and jobs
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in jobs)
    dates = [j["posted_on"] for j in jobs]
    assert dates == sorted(dates, reverse=True)

def test_jobs_endpoint_without_params_returns_fresher_feed():
    r = client.get("/jobs")
    assert r.status_code == 200
    assert len(r.json()) == 206

def test_jobs_endpoint_fresher_only_false_returns_more():
    assert len(client.get("/jobs", params={"fresher_only": "false"}).json()) == 300

def test_jobs_endpoint_unknown_city_is_empty_list():
    r = client.get("/jobs", params={"city": "Atlantis"})
    assert r.status_code == 200 and r.json() == []
