import shutil,subprocess
def verify_cli():
 if not shutil.which('harbor'): raise RuntimeError('harbor executable not found on PATH')
 v=subprocess.run(['harbor','--version'],capture_output=True,text=True); h=subprocess.run(['harbor','run','--help'],capture_output=True,text=True)
 text=h.stdout+h.stderr; missing=[x for x in ('-p','-a','-k','-o','--no-delete','-y') if x not in text]
 if missing: raise RuntimeError('Harbor CLI incompatible; missing flags: '+', '.join(missing))
 return {'version':v.stdout+v.stderr,'help':text}
def run_harbor(task,agent,out):
 verify_cli(); cmd=['harbor','run','-p',str(task),'-a',agent,'-k','1','-o',str(out),'--no-delete','-y']; r=subprocess.run(cmd,capture_output=True,text=True)
 return {'command':cmd,'returncode':r.returncode,'stdout':r.stdout,'stderr':r.stderr}
