#!/bin/sh
set -eu
cd "$(dirname "$0")"
if ! command -v lean >/dev/null 2>&1; then export PATH="$HOME/.elan/bin:$PATH"; fi
export PATH="$(lean --print-prefix)/bin:$PATH"
export LEAN_PATH=.
lean --version
for src in ../verification/Core ../verification/Incidence ../verification/Strong Consequences Colour Gate Bundle
do
  name=${src##*/}
  lean -R "$(dirname "$src")" -o "$name.olean" "$src.lean"
  leanchecker -v "$name"
  leanchecker-paranoid -v "$name"
done
leanexport Bundle -- Core.triangleDecision Robust.colourDecision Gate.marked Gate.room Gate.transcripts > Proof.ndjson
leanchecker-paranoid --from-export Proof.ndjson
nanoda_bin nanoda.json
