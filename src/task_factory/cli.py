import argparse,json,sys
from .pipeline import run_pipeline
from .harbor_adapter import verify_cli
def main():
 p=argparse.ArgumentParser(); p.add_argument('command',choices=['analyze','generate','validate','all','harbor-check']); p.add_argument('--dry-run',action='store_true'); a=p.parse_args()
 try:
  if a.command=='harbor-check': print(json.dumps(verify_cli(),indent=2)); return 0
  print('Run completed:',run_pipeline(a.command,a.dry_run)); return 0
 except Exception as e: print('ERROR:',e,file=sys.stderr); return 1
if __name__=='__main__': raise SystemExit(main())
