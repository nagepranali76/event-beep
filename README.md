# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
See `ISSUE.md` for the task and `NOTES.md` for what changed.

## Setup

```
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pytest -q
```

## API

```
uvicorn jobfeed.api:app --reload
```

`GET http://127.0.0.1:8000/jobs?city=Pune&q=analyst` returns matching fresher posts as JSON, newest first.
Optional `fresher_only=false` includes experienced roles. Interactive docs at `/docs`.

## Web page

Static, mobile-first page in `web/` with a city filter and role search.

```
python scripts/build_web.py              # regenerate web/feed.json after changing data or logic
python -m http.server 8080 --directory web
```

Vercel deploys `web/` using `vercel.json` (it runs the build script first).
