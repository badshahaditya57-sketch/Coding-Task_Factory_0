#!/usr/bin/env bash
set -euo pipefail
mkdir -p /logs/verifier
cd /workspace/click
python -m pytest -q /tests/test_feature.py /tests/test_regression.py
