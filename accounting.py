import json
import os
from urllib.request import Request, urlopen

# The accounting service that the ledger exports its entries to
ACCOUNTING_URL = "https://accounting.example/api/entries"
TOKEN_VARIABLE = "ACCOUNTING_TOKEN"


def token():
    value = os.environ.get(TOKEN_VARIABLE)
    if not value:
        raise RuntimeError("the environment variable " + TOKEN_VARIABLE + " is not set")
    return value


def export(entries):
    request = Request(ACCOUNTING_URL, data=json.dumps(entries).encode(), method="POST")
    request.add_header("Content-Type", "application/json")
    request.add_header("Authorization", "Bearer " + token())
    with urlopen(request, timeout=10):
        return len(entries)
