import json
from pathlib import Path
def write_report(run,records):
 d={'tasks':records,'summary':{'task_count':len(records),'validated_count':sum(bool(x.get('validation',{}).get('passed')) for x in records)}}
 (Path(run)/'report.json').write_text(json.dumps(d,indent=2)); lines=['# Task Factory Report','',f"Tasks: {d['summary']['task_count']}",f"Validated: {d['summary']['validated_count']}",'']
 for x in records:
  v=x.get('validation',{}); lines += [f"## {x['task_id']}",f"Feature: {x.get('feature','')}",f"Tags: {x.get('tags',[])}",f"NOP: {v.get('nop',{}).get('reward')}",f"Oracle: {v.get('oracle',{}).get('reward')}",f"Retries: {x.get('retries',0)}",f"Mutation score: {x.get('mutation',{}).get('mutation_score')}",'']
 (Path(run)/'report.md').write_text('\n'.join(lines)); return d
