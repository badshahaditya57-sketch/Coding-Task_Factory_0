from pathlib import Path

import pytest

from task_factory.planner import render_brief, write_task_briefs


IDEAS = [
    {
        "title": "Reusable command invocation profiles",
        "module": "src/click/core.py",
        "behavior": "invocation-profile-loading",
        "tags": ["command", "profile"],
    },
    {
        "title": "Declarative option groups",
        "module": "src/click/option_groups.py",
        "behavior": "option-group-declaration",
        "tags": ["options", "grouping"],
    },
]


def test_rendered_brief_is_explicitly_unverified():
    brief = render_brief(IDEAS[0], "a" * 40)
    assert "DRAFT" in brief
    assert "not an implementation" in brief
    assert "a" * 40 in brief
    assert "Acceptance criteria" in brief
    assert "Harbor NOP/Oracle" in brief


def test_writes_one_brief_per_idea(tmp_path):
    paths = write_task_briefs(IDEAS, tmp_path / "briefs", "b" * 40)
    assert len(paths) == len(IDEAS)
    assert all(path.is_file() for path in paths)
    assert "Reusable command invocation profiles" in paths[0].read_text()


def test_rejects_incomplete_idea(tmp_path):
    with pytest.raises(ValueError, match="missing required text fields"):
        write_task_briefs([{"title": "Incomplete"}], tmp_path, "c" * 40)
