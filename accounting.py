import json
import os
from urllib.request import Request, urlopen

# The accounting service that the ledger exports its entries to
ACCOUNTING_URL = "https://accounting.example/api/entries"


def export(entries):
    token = os.environ["ACCOUNTING_TOKEN"]  # no default: fails if not configured
    request = Request(ACCOUNTING_URL, data=json.dumps(entries).encode(), method="POST")
    request.add_header("Content-Type", "application/json")
    request.add_header("Authorization", "Bearer " + token)
    with urlopen(request, timeout=10):
        return len(entries)
