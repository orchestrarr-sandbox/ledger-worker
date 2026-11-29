# Accounting token removal

- Removed the hard-coded token from `accounting.py` (line 6). `export()` now reads `ACCOUNTING_TOKEN` from the environment and raises if it is unset. There is no default.
- Searched the whole working tree (README.md, SCENARIOS.md, Dockerfile, .dockerignore, .gitignore, requirements.txt, app.py, tests/, .github/) for the token value and for token/secret/api-key patterns. The only occurrence was `accounting.py`.
- Git history still contains the value (commits that added it); it is a placeholder, but if it was ever real it must be rotated.
- Tests: `tests/test_accounting.py` sets the variable via monkeypatch and checks that export fails without it.
