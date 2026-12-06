import json,subprocess
from pathlib import Path
def analyze(repo,out):
 if not (repo/'.git').exists(): raise RuntimeError(f'Click checkout missing: {repo}; run make resolve-commit')
 git=lambda *a: subprocess.check_output(['git','-C',str(repo),*a],text=True).strip()
 fs=git('ls-files').splitlines(); py=[x for x in fs if x.endswith('.py')]; ts=[x for x in fs if x.startswith('tests/') and x.endswith('.py')]
 d={'commit':git('rev-parse','HEAD'),'tracked_files':len(fs),'python_files':len(py),'test_files':ts,'top_level':sorted({x.split('/')[0] for x in fs if '/' in x})}
 (out/'repo_analysis.json').write_text(json.dumps(d,indent=2)); (out/'repo_context.md').write_text('# Click repository context\n\n'+json.dumps(d,indent=2)); return d
