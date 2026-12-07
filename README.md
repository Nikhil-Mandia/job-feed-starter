# job-feed-starter

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.

```
py -3 -m pip install -r requirements.txt pytest
py -3 -m pytest -q
py -3 server.py
```

`GET /jobs?city=Pune&q=analyst` returns JSON, newest `posted_on` first. Freshers only unless `fresher_only=false`. See `NOTES.md`.
