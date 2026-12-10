from jobfeed.feed import search, load

JOBS = [
    {"id": "1", "company": "Acme Labs", "title": "Data Analyst", "city": "Pune", "experience": "0-2 yrs", "posted_on": "2026-11-10", "url": "https://x/1"},
    {"id": "2", "company": "Acme Labs", "title": "DATA ANALYST", "city": "PUNE", "experience": "0-2 yrs", "posted_on": "2026-11-10", "url": "https://x/1?utm_source=feed"},
    {"id": "3", "company": "Kite", "title": "Senior Data Analyst", "city": "Pune", "experience": "3-5 years", "posted_on": "2026-11-20", "url": "https://x/3"},
    {"id": "4", "company": "Orbit", "title": "Backend Engineer", "city": "bangalore", "experience": "Fresher", "posted_on": "2026-11-25", "url": "https://x/4"},
    {"id": "5", "company": "Orbit", "title": "Business Analyst", "city": "Pune", "experience": "1-3 years", "posted_on": "2026-11-28", "url": "https://x/5"},
]

def ids(results):
    return [j["id"] for j in results]

def test_defaults_return_deduped_fresher_feed_newest_first():
    assert ids(search(JOBS)) == ["5", "4", "1"]

def test_city_filter_ignores_case_and_aliases():
    assert ids(search(JOBS, city="Bangalore")) == ["4"]
    assert ids(search(JOBS, city="bengaluru")) == ["4"]
    assert ids(search(JOBS, city="pune")) == ["5", "1"]

def test_role_contains_is_case_insensitive_substring():
    assert ids(search(JOBS, role_contains="ANALYST")) == ["5", "1"]

def test_combined_filters():
    assert ids(search(JOBS, city="Pune", role_contains="data")) == ["1"]

def test_fresher_only_false_includes_experienced_posts():
    assert ids(search(JOBS, city="Pune", role_contains="analyst", fresher_only=False)) == ["5", "3", "1"]

def test_blank_filters_are_ignored_and_no_match_is_empty():
    assert ids(search(JOBS, city="  ", role_contains="")) == ids(search(JOBS))
    assert search(JOBS, city="Atlantis") == []

def test_real_data_results_are_fresher_sorted_and_clean():
    results = search(load(), city="Pune", role_contains="analyst")
    assert results
    dates = [j["posted_on"] for j in results]
    assert dates == sorted(dates, reverse=True)
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in results)
