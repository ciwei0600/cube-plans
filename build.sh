#!/bin/sh
# Re-draw instruction images into data/ (all plans, or only the given ids). The service picks them up immediately.
set -e
cd "$(dirname "$0")/generator"
python3 build.py ../data "$@" 2>&1 | grep -v "bad X server" || true
# per-age bundles (contents page + every plan) for printing everything at once
python3 bundle.py ../data
