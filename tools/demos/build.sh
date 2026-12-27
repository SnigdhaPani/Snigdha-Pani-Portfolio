#!/bin/bash
# Rebuilds demos/researchnest and demos/influencehub from the public GitHub code.
# Usage: tools/demos/build.sh [work-folder]   (needs git, node and python3)
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"; root="$(cd "$here/../.." && pwd)"
work="${1:-$(mktemp -d)}"; mkdir -p "$work" "$root/demos"
[ -d "$work/rn" ] || git clone -q --depth 1 https://github.com/SnigdhaPani/ResearchNest.git "$work/rn"
[ -d "$work/ih" ] || git clone -q --depth 1 https://github.com/SnigdhaPani/influencehub.git "$work/ih"
one() { # name, frontend folder, entry file, output folder
  local fe="$2"
  git -C "$fe" checkout -q -- .
  cp "$here/common.js" "$fe/src/demo-common.js"; cp "$here/$1.js" "$fe/src/demo.js"
  python3 "$here/patch.py" "$1" "$fe" "$3"
  [ -d "$fe/node_modules" ] || (cd "$fe" && npm ci --ignore-scripts --no-audit --no-fund)
  if [ "$1" = researchnest ]; then (cd "$fe" && PUBLIC_URL=. GENERATE_SOURCEMAP=false REACT_APP_API_URL=http://demo.local/api npx react-scripts build)
  else (cd "$fe" && npx vite build --base=./); fi
  rm -rf "$root/demos/$1"; cp -R "$fe/$4" "$root/demos/$1"
}
one researchnest "$work/rn/Frontend" src/index.js build > "$work/rn.log" 2>&1 & a=$!
one influencehub "$work/ih/influencehub/frontend" src/main.jsx dist > "$work/ih.log" 2>&1 & b=$!
s=0; wait $a || { s=1; tail -30 "$work/rn.log"; }; wait $b || { s=1; tail -30 "$work/ih.log"; }
exit $s
