"""Generate a STANDARD Archivist GeoBrief for Istanbul, Turkiye.

Prerequisites:
    export ARCHIVIST_API_KEY=YOUR_ARCHIVIST_API_KEY

The base URL defaults to https://archivistgeo.com.
Override with ARCHIVIST_BASE_URL if using a different deployment.

Requires the `requests` library:
    pip install requests
"""

import json
import os
import sys

import requests

API_KEY = os.getenv("ARCHIVIST_API_KEY")
if not API_KEY:
    print("Set ARCHIVIST_API_KEY to your Archivist API key.", file=sys.stderr)
    sys.exit(1)

BASE_URL = os.getenv("ARCHIVIST_BASE_URL", "https://archivistgeo.com")
QUERY = "Istanbul, Turkiye"
MODE = "standard"

url = f"{BASE_URL}/api/report"
params = {"query": QUERY, "mode": MODE}
headers = {"Authorization": f"Bearer {API_KEY}"}

try:
    res = requests.get(url, params=params, headers=headers, timeout=30)
    res.raise_for_status()
    report = res.json()
    print(json.dumps(report, indent=2, ensure_ascii=False))
except requests.exceptions.RequestException as e:
    print(f"Archivist API request failed: {e}", file=sys.stderr)
    if hasattr(e, "response") and e.response is not None:
        print(e.response.text, file=sys.stderr)
    sys.exit(1)
