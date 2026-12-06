from pathlib import Path
import os

import yaml

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


def load_config(path="config.yaml"):
    config_path = Path(path)
    if not config_path.is_file():
        raise FileNotFoundError(f"Configuration file not found: {config_path}")
    data = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("config.yaml must contain a YAML mapping")
    for section in ("repo", "pipeline", "llm"):
        if not isinstance(data.get(section), dict):
            raise ValueError(f"config.yaml is missing the '{section}' mapping")
    data["llm"]["provider"] = os.getenv(
        "LLM_PROVIDER", data["llm"].get("provider", "mock")
    ).lower()
    if data["llm"]["provider"] not in ("mock", "openai", "anthropic"):
        raise ValueError("llm.provider must be mock, openai, or anthropic")
    return data
