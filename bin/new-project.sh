#!/usr/bin/env bash
# Usage: new-project.sh <name>  -> projects/YYYY-MM-DD_<name> from the Remotion template
set -euo pipefail
S=$(cd "$(dirname "$0")/.." && pwd); [ $# -eq 1 ] || { echo "usage: $0 <name>"; exit 1; }
P="$S/projects/$(date +%F)_$1"; [ -e "$P" ] && { echo "exists: $P"; exit 1; }
mkdir -p "$P"/{source,research,script,render,qc}
mkdir -p "$P/remotion" && (cd "$S/templates/remotion" && tar cf - --exclude=node_modules .) | tar xf - -C "$P/remotion"
ln -s ../../../templates/remotion/node_modules "$P/remotion/node_modules"   # relative: works in any clone; shares deps, saves ~300 MB
mkdir -p "$P/remotion/public"   # template has no public/ in git
echo '{"scenes":[],"captions":[]}' > "$P/remotion/public/project.json"
echo "$P"
