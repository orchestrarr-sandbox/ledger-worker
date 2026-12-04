# ledger-worker

A **deliberately rotten** small Flask service (a ledger of entries) of a sandbox organisation. It exists to test an orchestrator of coding agents
on a second style of project: Python, `pip`, `pytest`, a container. See [SCENARIOS.md](SCENARIOS.md). Never reuse anything from it.

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
pytest
flask --app app run        # http://localhost:5000/health
```

## Dependency audit notes

Flask was upgraded to 3.1.x (Werkzeug 3.1.x, Jinja2 3.1, MarkupSafe 3, itsdangerous 2.2, click 8.1); the Dockerfile now uses `python:3.12`, as CI does.
`pip-audit -r requirements.txt` still reports known advisories in the other pins, deliberately left alone (no major upgrades chased here):
PyYAML 5.3 (and `/import` loads untrusted YAML with the unsafe loader), requests 2.19.1, urllib3 1.23, idna 2.7 (transitive) and pytest 6.2.5.
