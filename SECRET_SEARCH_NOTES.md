# Search for the accounting token

The token was a hard-coded constant in `accounting.py`. It is now read from the `ACCOUNTING_TOKEN` environment variable, and the export fails with an error if the variable is not set. No default is embedded.

## Files checked (all 13 tracked files, in the working tree)
`.dockerignore`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/dependabot.yml`, `.github/workflows/ci.yml`, `.gitignore`, `Dockerfile`, `README.md`, `SCENARIOS.md`, `accounting.py`, `app.py`, `requirements.txt`, `tests/test_accounting.py`, `tests/test_app.py`. (13 files are tracked.)

## Findings
- Working tree: the value occurred only in `accounting.py` (line 6). It is removed. No other file contains it. The tests now use a fake value set by the test.
- Git history: the value is present in earlier commits of `accounting.py` (it was added and removed several times, e.g. by commits titled "read the accounting token from ACCOUNTING_TOKEN"). History is not rewritten here. The token should be treated as exposed and rotated by the maintainer.
- Deployment: `ACCOUNTING_TOKEN` must be supplied at runtime (e.g. `docker run -e ACCOUNTING_TOKEN=...`). The CI needs no secret, since the tests set their own value.
