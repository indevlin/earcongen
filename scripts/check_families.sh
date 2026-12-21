#!/usr/bin/env bash
# Generates every family into a temporary folder and runs earconcheck.py over it.
# The droid families are ring-modulated, so they're checked with --modulated.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
PY="${PYTHON:-python3}"
OUT=$(mktemp -d)
trap 'rm -rf "$OUT"' EXIT

for family in core ui system message progress; do
    "$PY" earcongen.py --family "$family" --out "$OUT/$family" > /dev/null
done
"$PY" earcongen.py --r2 --out "$OUT/r2" > /dev/null
"$PY" earcongen.py --r2-full --out "$OUT/r2-full" > /dev/null
"$PY" earconcheck.py "$OUT"/core/*.wav "$OUT"/ui/*.wav "$OUT"/system/*.wav "$OUT"/message/*.wav "$OUT"/progress/*.wav
"$PY" earconcheck.py --modulated "$OUT"/r2/*.wav "$OUT"/r2-full/*.wav
