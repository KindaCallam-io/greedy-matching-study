#!/bin/sh
set -eu
cd "$(dirname "$0")"
pwd -P
if ! command -v lean >/dev/null 2>&1; then export PATH="$HOME/.elan/bin:$PATH"; fi
export PATH="$(lean --print-prefix)/bin:$PATH"
export LEAN_PATH=.
lean --version
for name in Core Incidence Strong; do
  lean -o "$name.olean" "$name.lean"
  leanchecker -v "$name"
  leanchecker-paranoid -v "$name"
done
leanexport Strong -- Core.mainResult Core.decision Core.graphDecision > Proof.ndjson
leanchecker-paranoid --from-export Proof.ndjson
nanoda_bin nanoda.json
