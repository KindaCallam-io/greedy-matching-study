#!/bin/sh
set -eu
cd "$(dirname "$0")"
if ! command -v lean >/dev/null 2>&1; then export PATH="$HOME/.elan/bin:$PATH"; fi
export PATH="$(lean --print-prefix)/bin:$PATH"
export LEAN_PATH=.
lean --version
for name in Core Incidence Strong Shift Mixed Audit; do
  lean -o "$name.olean" "$name.lean"
  leanchecker -v "$name"
  leanchecker-paranoid -v "$name"
done
leanexport Audit -- Core.mainResult Core.decision Core.graphDecision Core.Rows.build Core.fixed_marker_fails \
  Mixed.onePerIndex Mixed.cover Mixed.productSizes > Proof.ndjson
leanchecker-paranoid --from-export Proof.ndjson
nanoda_bin nanoda.json
