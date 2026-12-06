#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; RUN="${1:-}"
if [[ -z "$RUN" ]]; then RUN="$(find "$ROOT/runs" -mindepth 1 -maxdepth 1 -type d | sort | tail -n1)"; fi
[[ -d "$RUN" ]] || { echo "Usage: $0 runs/<timestamp>" >&2; exit 2; }
mkdir -p "$ROOT/docs/validation"; cp -a "$RUN"/. "$ROOT/docs/validation"/; echo "Evidence copied to docs/validation"
