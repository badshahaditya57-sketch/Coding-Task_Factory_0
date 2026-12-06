#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; cd "$ROOT"
REPO_URL="${REPO_URL:-https://github.com/pallets/click.git}"; REPO_DIR="${REPO_DIR:-.cache/click}"; TAG="${CLICK_TAG:-latest}"
mkdir -p .cache runs
if [[ ! -d "$REPO_DIR/.git" ]]; then git clone "$REPO_URL" "$REPO_DIR"; fi
git -C "$REPO_DIR" fetch --tags --force
if [[ "$TAG" == latest ]]; then TAG="$(git -C "$REPO_DIR" tag --list | grep -E '^v?[0-9]+\.[0-9]+(\.[0-9]+)?$' | sort -V | tail -n 1)"; fi
[[ -n "$TAG" ]] || { echo 'No stable numeric release tag found' >&2; exit 2; }
git -C "$REPO_DIR" checkout --detach "$TAG"
HASH="$(git -C "$REPO_DIR" rev-parse "${TAG}^{commit}")"
[[ "$HASH" =~ ^[0-9a-f]{40}$ ]] || { echo "Invalid full commit: $HASH" >&2; exit 3; }
python - "$HASH" "$TAG" <<'PYCODE'
import pathlib,re,sys
p=pathlib.Path('config.yaml'); s=p.read_text(); s=re.sub(r'(?m)^base_commit:.*$',f'base_commit: "{sys.argv[1]}"',s); s=re.sub(r'(?m)^  tag:.*$',f'  tag: "{sys.argv[2]}"',s); p.write_text(s)
PYCODE
python -m pip install -e "$REPO_DIR"
(cd "$REPO_DIR" && python -m pytest) 2>&1 | tee runs-resolve-tests.log
echo "Verified base commit: $HASH"
