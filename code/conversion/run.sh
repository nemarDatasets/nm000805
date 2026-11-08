#!/usr/bin/env bash
set -euo pipefail
ROOT=$(cd "$1" && pwd)
PY=${PYTHON:-python}
OUT=$("$PY" -c 'import os,sys;print(os.path.abspath(sys.argv[1]))' "$2")
WORK=$("$PY" -c 'import os,sys;print(os.path.abspath(sys.argv[1]))' "${3:-$(mktemp -d)}")
HERE=$ROOT/code/conversion
cd "$HERE/scripts"
"$PY" "$HERE/reproduce.py" --id figshare_1619640 --source "$ROOT/sourcedata/figshare_1619640" --inputs "$ROOT/sourcedata/conversion_inputs" \
  --out "$OUT" --work "$WORK" --config "fnirs_bids/configs/figshare_1619640.json" --commit 2f8dfbcdfb
