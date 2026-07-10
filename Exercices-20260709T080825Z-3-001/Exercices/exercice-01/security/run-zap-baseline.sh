#!/usr/bin/env bash
set -euo pipefail

TARGET_URL="${1:-http://host.docker.internal:8000}"
REPORT_NAME="${2:-zap-baseline.html}"

mkdir -p reports

docker run --rm \
  -v "$(pwd)/reports:/zap/wrk:rw" \
  ghcr.io/zaproxy/zaproxy:stable \
  zap-baseline.py \
  -t "$TARGET_URL" \
  -r "$REPORT_NAME"

echo "Rapport ZAP genere : reports/$REPORT_NAME"
