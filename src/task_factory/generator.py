import json
from pathlib import Path
from .quality_gates import check_instruction,check_offline
SYSTEM="You create benchmark tasks for pallets/click. Return JSON with instruction, patch, feature_tests, regression_tests, fail_to_pass (non-empty list of pytest node IDs), and pass_to_pass (list of regression pytest node IDs). Instruction must fully specify API, signatures, behavior, errors and edge cases; every tested requirement must be written. Patch is a unified git diff. No bug fixes, network, credentials or security tasks."
def generate_task(provider,candidate,repo,commit,dest,retries=2):
 dest=Path(dest); (dest/'solution').mkdir(parents=True,exist_ok=True); (dest/'tests').mkdir(exist_ok=True)
 prompt=f'Candidate={candidate}; base={commit}. Inspect source and return complete JSON only.'; last=''
 for attempt in range(retries+1):
  try: d=json.loads(provider.complete(SYSTEM,prompt+' '+last))
  except Exception as e: last='Invalid JSON: '+str(e); continue
  if not all(k in d for k in ('instruction','patch','feature_tests','regression_tests','fail_to_pass','pass_to_pass')): last='Missing required output fields'; continue
  errors=check_instruction(d['instruction'])+check_offline(d['feature_tests']+d['regression_tests'])
  if errors: last='; '.join(errors); continue
  (dest/'instruction.md').write_text(d['instruction']); (dest/'solution/solution.patch').write_text(d['patch'])
  (dest/'solution/solve.sh').write_text('#!/usr/bin/env bash\nset -euo pipefail\ncd /workspace/click\ngit apply /solution/solution.patch\n')
  (dest/'tests/test_feature.py').write_text(d['feature_tests']); (dest/'tests/test_regression.py').write_text(d['regression_tests'])
  (dest/'tests/fail_to_pass.json').write_text(json.dumps(d.get('fail_to_pass', []), indent=2))
  (dest/'tests/pass_to_pass.json').write_text(json.dumps(d.get('pass_to_pass', []), indent=2))
  (dest/'tests/test.sh').write_text('''#!/usr/bin/env bash
set -euo pipefail
mkdir -p /logs/verifier
cd /workspace/click
python -m pytest -q /tests/test_regression.py || { echo 0.0 > /logs/verifier/reward.txt; exit 0; }
python -m pytest -q /tests/test_feature.py --junitxml=/tmp/feature-results.xml || true
python - <<'PYREPORT'
import xml.etree.ElementTree as ET
from pathlib import Path
root=ET.parse('/tmp/feature-results.xml').getroot()
node=root.find('.//testsuite')
if node is None:
    raise SystemExit('Feature test report missing')
total=int(node.attrib.get('tests', '0'))
failed=int(node.attrib.get('failures','0'))+int(node.attrib.get('errors','0'))+int(node.attrib.get('skipped','0'))
reward=0.0 if total == 0 else max(0.0,(total-failed)/total)
Path('/logs/verifier/reward.txt').write_text(f'{reward:.6f}\n')
PYREPORT
''')
  (dest/'environment').mkdir(exist_ok=True)
  (dest/'environment/Dockerfile').write_text(f'''FROM python:3.11-slim
RUN apt-get update && apt-get install -y --no-install-recommends git && rm -rf /var/lib/apt/lists/*
WORKDIR /workspace
RUN git clone https://github.com/pallets/click.git /workspace/click && git -C /workspace/click checkout --detach {commit} && python -m pip install -e /workspace/click pytest
''')
  (dest/'task.toml').write_text(f'''schema_version = "1.0"
[task]
name = "innodata/{dest.name}"
version = "0.1.0"
description = "Generated Click feature task"
keywords = ["click", "python", "feature-development"]
[metadata]
difficulty = "medium"
category = "programming"
tags = ["{candidate.get('module','feature')}", "{candidate.get('behavior','new-behavior')}"]
repository = "https://github.com/pallets/click.git"
base_commit = "{commit}"
license = "BSD-3-Clause"
[agent]
timeout_sec = 900.0
[verifier]
timeout_sec = 900.0
[environment]
build_timeout_sec = 900.0
network_mode = "none"
''')
  for sh in (dest/'solution/solve.sh', dest/'tests/test.sh'): sh.chmod(0o755)
  return {'retries':attempt,'status':'generated'}
 raise RuntimeError('Generation failed after bounded retries: '+last)
