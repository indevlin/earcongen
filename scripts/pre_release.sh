#!/usr/bin/env bash
# Run before a release is committed, after version and CHANGELOG.md are written: the
# tests and the family checks have to pass. $1 is the release version.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

QT_QPA_PLATFORM=offscreen python3 -m pytest -q
scripts/check_families.sh
