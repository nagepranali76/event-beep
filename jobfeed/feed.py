"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re
from pathlib import Path

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

DEFAULT_DATA = Path(__file__).resolve().parent.parent / "data" / "jobs.json"

def load(path=DEFAULT_DATA):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def canonical_url(url):
    """URL without query string (tracking params) or fragment, for comparing posts."""
    return url.split("#", 1)[0].split("?", 1)[0].rstrip("/").lower()

def _dedupe_key(job):
    return (
        job["company"].strip().lower(),
        job["title"].strip().lower(),
        normalize_city(job["city"]).lower(),
        canonical_url(job.get("url", "")),
    )

def dedupe(jobs):
    """Remove the same post listed twice: same company + title + city + URL,
    ignoring case, city aliases and tracking params on the URL."""
    seen, out = set(), []
    for j in jobs:
        k = _dedupe_key(j)
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    # Filter before deduping so a non-fresher copy can never hide a fresher post.
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe([j for j in jobs if is_fresher(j)])]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Cleaned, deduped posts matching the filters, newest first.

    city: matched after alias/case normalization ("bangalore" finds Bengaluru).
    role_contains: case-insensitive substring of the title.
    fresher_only: keep only posts accepting 0-1 years (default True).
    Empty or whitespace-only filters are ignored.
    """
    if fresher_only:
        results = fresher_feed(jobs)
    else:
        results = [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]

    if city and city.strip():
        want = normalize_city(city).lower()
        results = [j for j in results if j["city"].lower() == want]

    if role_contains and role_contains.strip():
        needle = role_contains.strip().lower()
        results = [j for j in results if needle in j["title"].lower()]

    # posted_on is ISO YYYY-MM-DD, so string order is date order.
    return sorted(results, key=lambda j: j["posted_on"], reverse=True)
