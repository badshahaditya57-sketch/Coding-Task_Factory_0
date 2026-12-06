#!/usr/bin/env bash
set -euo pipefail
cd /workspace/click
if [[ ! -s /solution/solution.patch ]]; then echo 'UNVERIFIED: regenerate solution patch' >&2; exit 3; fi
git apply /solution/solution.patch
