import os

from .base import LLMProvider


class AnthropicProvider(LLMProvider):
    def __init__(self, model="claude-sonnet-4-5", temperature=0, max_tokens=8000):
        if not os.getenv("ANTHROPIC_API_KEY"):
            raise RuntimeError("ANTHROPIC_API_KEY is required")
        from anthropic import Anthropic

        self.client = Anthropic()
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens

    def complete(self, system, prompt):
        response = self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            system=system,
            messages=[{"role": "user", "content": prompt}],
        )
        return "".join(
            block.text for block in response.content
            if getattr(block, "type", "") == "text"
        )
