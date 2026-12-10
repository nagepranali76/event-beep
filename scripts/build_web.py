"""Write web/feed.json: the cleaned fresher feed (newest first) for the static page.

Uses the same Python logic as the API (jobfeed.feed.search), so the page and
GET /jobs never disagree. Run from anywhere:  python scripts/build_web.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from jobfeed.feed import load, search  # noqa: E402

OUT = ROOT / "web" / "feed.json"


def main():
    feed = search(load())
    OUT.write_text(json.dumps(feed, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {len(feed)} jobs to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
