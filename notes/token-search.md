# Accounting token search

Searched: every tracked and untracked file in the working tree (accounting.py, app.py, requirements.txt, Dockerfile, .dockerignore, .gitignore, README.md, SCENARIOS.md, tests/, .github/ workflows), using a recursive grep for the token value, and the git history with `git log --all -S`.

Found in the working tree: only accounting.py line 6 (now removed). No other file (code, tests, docs, Dockerfile, workflows, config) held it.

Found in git history: earlier commits on develop that introduced or removed the value (e.g. the "ledger exports its entries" feature commits). History cannot be rewritten here; because the value looked like a placeholder, a maintainer should decide whether the real token needs rotating.

The code now reads ACCOUNTING_TOKEN from the environment, with no default, and raises an error if unset. The token value is deliberately not written here.
