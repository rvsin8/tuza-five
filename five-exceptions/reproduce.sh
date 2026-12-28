#!/usr/bin/env bash
set -eu -o pipefail
cd "$(dirname "$0")"
bash certificate/run.sh
python3 -ISB audit5/verify.py
d="$(mktemp -d)"
trap 'rm -f "$d/generate.py" "$d/case5.bin.gz" "$d/new.bin" "$d/old.bin"; rmdir "$d"' EXIT
cp audit5/generate.py "$d/"
python3 -ISB "$d/generate.py"
gzip -dc "$d/case5.bin.gz" > "$d/new.bin"
gzip -dc audit5/case5.bin.gz > "$d/old.bin"
cmp "$d/new.bin" "$d/old.bin"
echo "Python proof regenerated identically."
bash examples/check.sh
python3 -ISB examples/three_books.py
python3 -ISB examples/verify_structure.py
python3 -ISB examples/verify_rank.py
