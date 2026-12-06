from pathlib import Path
from .harbor_adapter import run_harbor
def reward(out):
 for p in Path(out).rglob('reward.txt'):
  try:
   v=float(p.read_text().strip())
   if 0<=v<=1:return v
  except Exception: pass
 return None
def validate_task(task,run):
 d={}
 for a in ('nop','oracle'):
  o=Path(run)/(Path(task).name+'-'+a); r=run_harbor(task,a,o); (Path(run)/(Path(task).name+'-'+a+'.log')).write_text(r['stdout']+'\n'+r['stderr'])
  d[a]={'returncode':r['returncode'],'reward':reward(o),'command':r['command']}
 d['passed']=d['nop']['reward']==0.0 and d['oracle']['reward']==1.0; return d
