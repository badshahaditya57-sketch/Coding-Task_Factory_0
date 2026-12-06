import json

import pytest

from task_factory.ideation import ideate
from task_factory.llm.mock_provider import MockProvider


class Provider:
    def complete(self, system, prompt):
        return json.dumps([
            {"title": f"Feature {i}", "module": f"module_{i}",
             "behavior": f"behavior_{i}", "tags": [f"tag_{i}"]}
            for i in range(10)
        ])


def test_selects_five_distinct_ideas():
    selected = ideate(Provider(), "repository context")[1]
    assert len(selected) == 5
    assert len({x["module"] for x in selected}) == 5
    assert len({x["behavior"] for x in selected}) == 5


def test_mock_provider_returns_realistic_distinct_ideas():
    candidates, selected = ideate(MockProvider(), "Click repo", n=10, k=5)
    assert len(candidates) == 10
    assert len(selected) == 5
    assert all(x["title"] and x["module"] and x["behavior"] for x in selected)


def test_invalid_json_has_clear_error():
    class BadProvider:
        def complete(self, system, prompt):
            return "not json"

    with pytest.raises(ValueError, match="invalid JSON"):
        ideate(BadProvider(), "context")
