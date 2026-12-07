"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json
import re
from pathlib import Path

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}

_ROOT = Path(__file__).resolve().parent.parent


def load(path="data/jobs.json"):
    candidate = Path(path)
    if not candidate.is_file():
        candidate = _ROOT / path
    with candidate.open(encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    c = " ".join(str(city).split())
    return CITY_ALIASES.get(c.casefold(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = [int(n) for n in re.findall(r"\d+", e)]
    return min(nums) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def _fold(text):
    return " ".join(str(text).split()).casefold()


def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city).

    Comparison ignores case. City aliases count as the same city, so Delhi
    and New Delhi collapse. The URL is not part of the identity: a second
    copy that only adds utm_* query params is the same post. The first copy
    is kept, unchanged.
    """
    seen, out = set(), []
    for j in jobs:
        key = (_fold(j["company"]), _fold(j["title"]), normalize_city(j["city"]).casefold())
        if key not in seen:
            seen.add(key)
            out.append(j)
    return out


def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs. Newest posted_on first. Freshers only unless told otherwise."""
    city_key = normalize_city(city).casefold() if city and str(city).strip() else None
    needle = role_contains.strip().casefold() if role_contains and role_contains.strip() else None
    found = []
    for job in dedupe(jobs):
        item = dict(job, city=normalize_city(job["city"]))
        if fresher_only and not is_fresher(item):
            continue
        if city_key and item["city"].casefold() != city_key:
            continue
        if needle and needle not in item["title"].casefold():
            continue
        found.append(item)
    found.sort(key=lambda row: row.get("posted_on") or "", reverse=True)
    return found
