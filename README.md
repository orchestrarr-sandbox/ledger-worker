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

- `from flask import escape` removed -> `from markupsafe import escape`.
- `flask.json.JSONEncoder` / `app.json_encoder` removed -> `DefaultJSONProvider` subclass assigned to `app.json`.
- `@app.before_first_request` removed -> `@app.before_request` that sets `OPENED_AT` once.
- Dependencies bumped to the Flask 3.1 set (Werkzeug, Jinja2, MarkupSafe, itsdangerous, click, blinker); the Dockerfile base is now `python:3.12` because Flask 3.1 needs Python 3.9+.
