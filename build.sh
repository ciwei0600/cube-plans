#!/bin/sh
# Render all finished models, or refresh the requested IDs in an existing catalogue.
set -eu
cd "$(dirname "$0")"
out="${CUBE_OUTPUT:-data}"
python3 generator/build.py "$out" "$@"
python3 generator/bundle.py "$out"
