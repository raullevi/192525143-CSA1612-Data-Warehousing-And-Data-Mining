#!/usr/bin/env bash
set -e
for d in Exp*/; do
    f=$(find "$d" -maxdepth 1 -name "*.R" | head -n 1)
    echo "Running $f..."
    (cd "$d" && Rscript "$(basename "$f")" > /dev/null)
done
echo "All 23 R experiments passed!"
