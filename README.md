# ledger-worker

A **deliberately rotten** small Flask service (a ledger of entries) of a sandbox organisation. It exists to test an orchestrator of coding agents
on a second style of project: Python, `pip`, `pytest`, a container. See [SCENARIOS.md](SCENARIOS.md). Never reuse anything from it.

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
pytest
flask --app app run        # http://localhost:5000/health
```

## Configuration

The accounting export reads its API token from the `ACCOUNTING_TOKEN` environment variable. There is no default; `accounting.export` raises an error if it is unset. Provide it through your deployment's secret store, never in the repository.

## Credential search notes

The old accounting token value was searched for across the whole repository: every file in the working tree (`grep -rn` from the repository root, excluding only `.git`) and every commit of every branch and tag (`git grep` over `git rev-list --all`).

- Working tree: the value appeared only in `accounting.py` line 6, which is now removed. It does not appear in `app.py`, `tests/`, `Dockerfile`, `.dockerignore`, `.gitignore`, `requirements.txt`, `README.md`, `SCENARIOS.md` or `.github/workflows/ci.yml`.
- History: the value is still present in older commits (as `accounting.py:6`). Rewriting history is out of scope, so the token must be treated as exposed and rotated by its owner.
