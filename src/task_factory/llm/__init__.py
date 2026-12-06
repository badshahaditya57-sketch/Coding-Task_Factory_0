from .mock_provider import MockProvider
from .openai_provider import OpenAIProvider
from .anthropic_provider import AnthropicProvider
def create_provider(c,dry_run=False):
 if dry_run or c['llm'].get('provider')=='mock': return MockProvider()
 p=c['llm']['provider']; q=c['pipeline']; x=c['llm']
 if p=='openai': return OpenAIProvider(x.get('openai_model','gpt-4.1'),q.get('temperature',0),x.get('max_tokens',8000))
 if p=='anthropic': return AnthropicProvider(x.get('anthropic_model','claude-sonnet-4-5'),q.get('temperature',0),x.get('max_tokens',8000))
 raise ValueError('Unknown LLM provider: '+p)
