// Fresher job feed page.
// feed.json is already cleaned, deduped, fresher-only and newest first
// (built by scripts/build_web.py from jobfeed.feed.search), so this file only filters.
(function () {
  "use strict";

  const els = {
    q: document.getElementById("q"),
    city: document.getElementById("city"),
    status: document.getElementById("status"),
    list: document.getElementById("jobs"),
    empty: document.getElementById("empty"),
    clear: document.getElementById("clear"),
    tpl: document.getElementById("job-card"),
  };

  const dateFmt = new Intl.DateTimeFormat("en-IN", { day: "numeric", month: "short", year: "numeric" });
  let jobs = [];

  // Display only: some source titles are ALL CAPS ("DATA ANALYST").
  function displayTitle(title) {
    if (title !== title.toUpperCase()) return title;
    return title.toLowerCase().replace(/\b\w/g, (c) => c.toUpperCase());
  }

  function formatDate(iso) {
    const [y, m, d] = iso.split("-").map(Number);
    return dateFmt.format(new Date(y, m - 1, d));
  }

  // Same rule as the API's role_contains: case-insensitive substring of the title.
  function filterJobs(q, city) {
    const needle = q.trim().toLowerCase();
    return jobs.filter(
      (j) => (!city || j.city === city) && (!needle || j.title.toLowerCase().includes(needle))
    );
  }

  function fillCities() {
    const counts = new Map();
    for (const j of jobs) counts.set(j.city, (counts.get(j.city) || 0) + 1);
    els.city.options[0].textContent = `All cities (${jobs.length})`;
    [...counts.keys()].sort((a, b) => a.localeCompare(b)).forEach((city) => {
      els.city.add(new Option(`${city} (${counts.get(city)})`, city));
    });
  }

  function card(job) {
    const node = els.tpl.content.cloneNode(true);
    const title = displayTitle(job.title);
    node.querySelector(".job-title").textContent = title;
    node.querySelector(".job-company").textContent = job.company;
    node.querySelector(".job-city").textContent = job.city;
    const time = node.querySelector(".job-date");
    time.dateTime = job.posted_on;
    time.textContent = "Posted " + formatDate(job.posted_on);
    node.querySelector(".badge").textContent = job.experience;
    const link = node.querySelector(".apply");
    link.href = job.url;
    link.querySelector(".visually-hidden").textContent = `: ${title} at ${job.company}`;
    return node;
  }

  function render() {
    const q = els.q.value;
    const city = els.city.value;
    const results = filterJobs(q, city);

    const frag = document.createDocumentFragment();
    results.forEach((j) => frag.appendChild(card(j)));
    els.list.replaceChildren(frag);

    els.empty.hidden = results.length > 0;
    els.status.textContent =
      results.length === jobs.length
        ? `${jobs.length} jobs, newest first`
        : `${results.length} of ${jobs.length} jobs, newest first`;

    syncUrl(q.trim(), city);
  }

  // Keep filters in the URL so a filtered view can be shared or bookmarked.
  function syncUrl(q, city) {
    const params = new URLSearchParams();
    if (city) params.set("city", city);
    if (q) params.set("q", q);
    const qs = params.toString();
    history.replaceState(null, "", qs ? `?${qs}` : location.pathname);
  }

  function readUrl() {
    const params = new URLSearchParams(location.search);
    els.q.value = params.get("q") || "";
    const want = (params.get("city") || "").trim().toLowerCase();
    const match = [...els.city.options].find((o) => o.value && o.value.toLowerCase() === want);
    els.city.value = match ? match.value : "";
  }

  async function init() {
    try {
      const res = await fetch("feed.json", { cache: "no-cache" });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      jobs = await res.json();
    } catch (err) {
      els.status.textContent = "Couldn't load jobs. Please refresh the page.";
      console.error(err);
      return;
    }
    fillCities();
    readUrl();
    render();

    els.q.addEventListener("input", render);
    els.city.addEventListener("change", render);
    els.q.form.addEventListener("submit", (e) => {
      e.preventDefault();
      els.q.blur(); // closes the mobile keyboard
    });
    els.clear.addEventListener("click", () => {
      els.q.value = "";
      els.city.value = "";
      render();
      els.q.focus();
    });
  }

  init();
})();
