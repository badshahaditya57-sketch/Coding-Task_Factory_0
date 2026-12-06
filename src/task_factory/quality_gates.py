import re
def check_instruction(text):
 errors=[]
 if len(text.strip())<450: errors.append('instruction too short')
 for s in ('API','error','edge','test'):
  if s.lower() not in text.lower(): errors.append('instruction missing explicit '+s)
 if re.search(r'\b(TODO|FIXME|TBD)\b',text,re.I): errors.append('unresolved marker in instruction')
 return errors
def check_offline(text):
 return ['network/credential dependency detected'] if any(s in text.lower() for s in ('requests.get(','api_key','http://','https://')) else []
