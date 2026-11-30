# ledger-worker

A **deliberately rotten** small Flask service (a ledger of entries) of a sandbox organisation. It exists to test an orchestrator of coding agents
on a second style of project: Python, `pip`, `pytest`, a container. See [SCENARIOS.md](SCENARIOS.md). Never reuse anything from it.

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
pytest
flask --app app run        # http://localhost:5000/health
```

## Flask 3.1 migration

Flask is pinned to 3.1.0 (needs Python >= 3.9); the Dockerfile base image moves from `python:3.7` to `python:3.11`.

- `from flask import escape` was removed: use `from markupsafe import escape`.
- `flask.json.JSONEncoder` and `app.json_encoder` were removed: the Decimal handling is now a `DefaultJSONProvider` subclass assigned to `app.json`.
- `@app.before_first_request` was removed: the ledger-open time is set in a `before_request` hook with `config.setdefault`, so it is recorded once, on the first request.
- Dependencies Flask 3 requires were bumped (Werkzeug 3.1, Jinja2 3.1, MarkupSafe 3, itsdangerous 2.2, click 8.1, blinker added). Tests are unchanged.
