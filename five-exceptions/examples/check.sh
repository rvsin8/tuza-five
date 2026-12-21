#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 -ISB books.py
python3 -ISB verify23.py
python3 -ISB check.py host23.json
