# Accounting token removal

Searched: every tracked file (accounting.py, app.py, tests/, Dockerfile, .dockerignore, .gitignore, requirements.txt, README.md, SCENARIOS.md, .github/) and the git history.

Found: the hardcoded token only in accounting.py line 6 in the working tree. It also exists in earlier commits of the history (it was removed and reintroduced several times); history is not rewritten here.

Fixed: accounting.py now reads ACCOUNTING_TOKEN from the environment when exporting, with no default, and raises an error if it is unset. Tests set it via monkeypatch and cover the missing case. README documents the variable.

Action for a person: treat the old token as exposed and rotate it; purge history if required.
