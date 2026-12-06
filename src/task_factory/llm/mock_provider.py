import json
import re

from .base import LLMProvider


# Deliberately returns feature proposals only. It does not fabricate patches,
# tests, or claims of successful task validation.
CLICK_FEATURE_IDEAS = [
    {
        "title": "Composable parameter value sources",
        "module": "src/click/core.py",
        "behavior": "parameter-source-composition",
        "tags": ["parameter", "source-precedence", "composition"],
    },
    {
        "title": "Structured shell completion metadata",
        "module": "src/click/shell_completion.py",
        "behavior": "completion-metadata",
        "tags": ["completion", "metadata", "shell"],
    },
    {
        "title": "Reusable command invocation profiles",
        "module": "src/click/core.py:command-profile",
        "behavior": "invocation-profile-loading",
        "tags": ["command", "invocation", "profile"],
    },
    {
        "title": "Declarative option groups",
        "module": "src/click/option_groups.py",
        "behavior": "option-group-declaration",
        "tags": ["options", "grouping", "declaration"],
    },
    {
        "title": "Context-scoped type conversion registry",
        "module": "src/click/types.py:registry",
        "behavior": "context-type-registry",
        "tags": ["types", "conversion", "registry"],
    },
    {
        "title": "Machine-readable help output",
        "module": "src/click/formatting.py:help",
        "behavior": "machine-readable-help",
        "tags": ["help", "serialization", "format"],
    },
    {
        "title": "Command tree introspection API",
        "module": "src/click/core.py:tree",
        "behavior": "command-tree-introspection",
        "tags": ["commands", "introspection", "tree"],
    },
    {
        "title": "Environment variable value decoders",
        "module": "src/click/core.py:env-decoder",
        "behavior": "environment-value-decoding",
        "tags": ["environment", "decoding", "parameters"],
    },
    {
        "title": "Prompt validation policy objects",
        "module": "src/click/termui.py:prompt",
        "behavior": "prompt-validation-policy",
        "tags": ["prompt", "validation", "policy"],
    },
    {
        "title": "Deterministic command parameter export",
        "module": "src/click/core.py:parameter-export",
        "behavior": "parameter-state-export",
        "tags": ["parameters", "state", "export"],
    },
]


class MockProvider(LLMProvider):
    """Offline provider for orchestration and ideation tests only.

    It intentionally refuses to fabricate implementation patches. Configure
    a real provider to author task instructions, tests, and solution diffs.
    """

    def complete(self, system, prompt):
        lower = prompt.lower()
        if "feature ideation" in lower or "ideation" in system.lower():
            match = re.search(r"propose\s+(\d+)", prompt, re.IGNORECASE)
            count = int(match.group(1)) if match else len(CLICK_FEATURE_IDEAS)
            return json.dumps(CLICK_FEATURE_IDEAS[:count], indent=2)

        return json.dumps({
            "mock": True,
            "error": "MockProvider only supports feature ideation. "
                     "A real OpenAI or Anthropic provider is required to "
                     "generate implementation patches and tests.",
        })
