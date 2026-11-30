import json
import os
from urllib.request import Request, urlopen

# The accounting service that the ledger exports its entries to
ACCOUNTING_URL = "https://accounting.example/api/entries"


def _token():
    # Read at call time; no default, fail loudly if it is not configured
    return os.environ["ACCOUNTING_TOKEN"]


def export(entries):
    request = Request(ACCOUNTING_URL, data=json.dumps(entries).encode(), method="POST")
    request.add_header("Content-Type", "application/json")
    request.add_header("Authorization", "Bearer " + _token())
    with urlopen(request, timeout=10):
        return len(entries)
