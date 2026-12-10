import json
from pathlib import Path

from jobfeed.feed import load, search

FEED = Path(__file__).resolve().parent.parent / "web" / "feed.json"

def test_committed_web_feed_matches_search_output():
    # If this fails, regenerate with:  python scripts/build_web.py
    assert json.loads(FEED.read_text(encoding="utf-8")) == search(load())
