# Notes

- **Broke:** `min_years` took the last number ("0-2 yrs" → 2), so freshers were dropped; city alias lookup and dedupe were case-sensitive; dedupe ignored URLs with tracking params.
- **Hidden bug:** `fresher_feed` deduped *before* filtering, and 61 company+title+city groups in the data are distinct posts (e.g. J005 Fresher vs J180 2+ yrs) — a senior post could hide a fresher one.
- **Changed:** case-insensitive aliases; `min_years` uses the smallest number; dedupe key = company + title + normalized city + URL without query/fragment (removes exactly the 25 true duplicates, 325 → 300); filter before dedupe (206 fresher posts).
- **Added:** `search(jobs, city, role_contains, fresher_only=True)` (newest first) and FastAPI `GET /jobs?city=&q=&fresher_only=`; tests in `tests/test_search.py`, `tests/test_api.py`.
- **Frontend:** static page in `web/`; `scripts/build_web.py` runs `search()` to write `web/feed.json`, so the page reuses the Python logic instead of re-implementing it in JS. Deployed on Vercel.
- **Threw away:** dedupe on company+title+city only (merges different posts); a JS port of the fresher rules (would drift from Python); hosting the API for the page (static JSON is enough).
- `load()` now reads UTF-8 and resolves `data/jobs.json` relative to the package, so it works from any working directory.
