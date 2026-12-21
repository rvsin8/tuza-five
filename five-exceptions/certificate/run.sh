#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
d="$(mktemp -d)"
trap 'rm -f "$d/groups" "$d/groups.log" "$d/verify" "$d/trace.txt" "$d/regen.txt"; rmdir "$d"' EXIT
c++ -std=c++17 -O3 -Wall -Wextra -pedantic verify.cpp -o "$d/verify"
gzip -dc groups.cert.gz > "$d/trace.txt"
"$d/verify" < "$d/trace.txt"
c++ -std=c++17 -O3 -Wall -Wextra -pedantic groups.cpp -o "$d/groups"
"$d/groups" "$d/regen.txt" | tee "$d/groups.log"
diff -u groups.log "$d/groups.log"
cmp "$d/trace.txt" "$d/regen.txt"
echo "Regenerated certificate agrees."
