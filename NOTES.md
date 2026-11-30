# Token removal notes

The accounting token is no longer in `accounting.py`; it is read from the `ACCOUNTING_TOKEN` environment variable on each export, with no default (a missing variable raises `KeyError`).

Search for the old value (not recorded here) and for the name `ACCOUNTING_TOKEN` / the `acct-` prefix, over all tracked files (`git ls-files`: .dockerignore, .github/*, .gitignore, Dockerfile, README.md, SCENARIOS.md, accounting.py, app.py, requirements.txt, tests/*) with `grep -rn`. The only hit was `accounting.py`. Git history was not rewritten; the value was a lab placeholder, but a real token should be revoked and rotated.
