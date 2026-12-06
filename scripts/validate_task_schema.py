#!/usr/bin/env python3
import argparse,pathlib,re,sys
try:
 import tomllib
except ImportError:
 import tomli as tomllib
REQUIRED=['instruction.md','solution/solution.patch','solution/solve.sh','tests/test.sh','tests/fail_to_pass.json','tests/pass_to_pass.json','environment/Dockerfile','task.toml']
def validate(root,allow_unresolved=False):
 errors=[]; tasks=sorted(p for p in root.iterdir() if p.is_dir() and not p.name.startswith('.'))
 if len(tasks)!=5: errors.append(f'expected 5 task dirs, found {len(tasks)}')
 for t in tasks:
  for f in REQUIRED:
   if not (t/f).is_file(): errors.append(f'{t.name}: missing {f}')
  p=t/'task.toml'
  if p.exists():
   try:
    d=tomllib.loads(p.read_text()); h=d.get('metadata',{}).get('base_commit')
    if not isinstance(h,str) or not re.fullmatch(r'[0-9a-f]{40}',h):
     if not (allow_unresolved and h=='UNRESOLVED'): errors.append(f'{t.name}: base_commit must be a full 40-character hash')
   except Exception as e: errors.append(f'{t.name}: invalid TOML: {e}')
 return errors
def main():
 a=argparse.ArgumentParser(); a.add_argument('--tasks-dir',default='tasks'); a.add_argument('--allow-unresolved',action='store_true'); x=a.parse_args(); es=validate(pathlib.Path(x.tasks_dir),x.allow_unresolved)
 if es: print('\n'.join('ERROR: '+e for e in es)); return 1
 print('Task schema check passed.'); return 0
if __name__=='__main__': sys.exit(main())
