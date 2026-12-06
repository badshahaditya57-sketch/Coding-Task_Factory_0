import os
from .base import LLMProvider
class OpenAIProvider(LLMProvider):
 def __init__(self,model='gpt-4.1',temperature=0,max_tokens=8000):
  if not os.getenv('OPENAI_API_KEY'): raise RuntimeError('OPENAI_API_KEY is required')
  from openai import OpenAI
  self.client=OpenAI(); self.model=model; self.temperature=temperature; self.max_tokens=max_tokens
 def complete(self,system,prompt):
  r=self.client.chat.completions.create(model=self.model,temperature=self.temperature,max_tokens=self.max_tokens,messages=[{'role':'system','content':system},{'role':'user','content':prompt}]); return r.choices[0].message.content or ''
