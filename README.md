# ledger-worker

A **deliberately rotten** small Flask service (a ledger of entries) of a sandbox organisation. It exists to test an orchestrator of coding agents
on a second style of project: Python, `pip`, `pytest`, a container. See [SCENARIOS.md](SCENARIOS.md). Never reuse anything from it.

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
pytest
flask --app app run        # http://localhost:5000/health
```

## Python 3.13 migration notes

The Docker base image moved from `python:3.7` (end-of-life June 2023) to `python:3.13`.
No code or dependency changes were needed: the pinned requirements install and all tests pass on 3.13.
Things to know:
- The old pins (Flask 1.1.2, Werkzeug 1.0.1, Jinja2 2.11.3) emit `ast.Str`/`ast.Constant` DeprecationWarnings on 3.12+; they will break on Python 3.14 and should be upgraded.
- PyYAML 5.3 builds from source on 3.13 (no wheel); `yaml.load(raw)` without a `Loader` works there but is an error in PyYAML 6 and is unsafe for untrusted input.
