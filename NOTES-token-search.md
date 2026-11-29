# Search for the exposed accounting token

Searched: every tracked file in the working tree (git grep, plus a recursive grep of all non-binary files excluding .git): accounting.py, app.py, tests/, README.md, SCENARIOS.md, Dockerfile, .dockerignore, requirements.txt, .gitignore, .github/workflows/ci.yml.
Also searched the full git history (git log --all -S) for the value.

Found:
- Working tree: the value appeared only in accounting.py line 6. Not in tests, docs, Dockerfile, workflows or config. It is removed.
- Git history: earlier commits contain it. History is not rewritten here; if the value is real it must be rotated.
The token is now read from the ACCOUNTING_TOKEN environment variable at export time, with no default.
