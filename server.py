"""Fresher job feed.

GET /            mobile page: city filter and role search
GET /jobs        JSON, newest first. Example: /jobs?city=Pune&q=analyst

Local: py -3 -m pip install -r requirements.txt && py -3 server.py
"""
import os
from pathlib import Path

from flask import Flask, jsonify, request, send_file

from jobfeed.feed import load, search

app = Flask(__name__)
PAGE = Path(__file__).resolve().parent / "templates" / "index.html"


def _wants_freshers(value):
    return (value or "true").strip().lower() not in {"0", "false", "no"}


@app.get("/")
def home():
    return send_file(PAGE)


@app.get("/jobs")
def jobs():
    rows = search(
        load(),
        city=request.args.get("city") or None,
        role_contains=request.args.get("q") or None,
        fresher_only=_wants_freshers(request.args.get("fresher_only")),
    )
    response = jsonify(rows)
    response.headers["Access-Control-Allow-Origin"] = "*"
    return response


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
