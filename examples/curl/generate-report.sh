#!/usr/bin/env bash
# Generate a STANDARD Archivist GeoBrief for Istanbul, Turkiye.
#
# Prerequisites:
#   export ARCHIVIST_API_KEY=YOUR_ARCHIVIST_API_KEY
#
# The base URL defaults to https://archivistgeo.com.
# Override with ARCHIVIST_BASE_URL if using a different deployment.

set -euo pipefail

: "${ARCHIVIST_BASE_URL:=https://archivistgeo.com}"
: "${ARCHIVIST_API_KEY:?Set ARCHIVIST_API_KEY to your Archivist API key}"

# --- Configuration ---
QUERY="Istanbul, Turkiye"
MODE="standard"

# --- Request ---
curl -s "${ARCHIVIST_BASE_URL}/api/report?query=${QUERY// /%20}&mode=${MODE}" \
  -H "Authorization: Bearer ${ARCHIVIST_API_KEY}" \
  | python3 -m json.tool 2>/dev/null || cat
