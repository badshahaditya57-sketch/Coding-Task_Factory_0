"""Create transparent offline planning briefs; never fabricate implementations."""
import re
from pathlib import Path


def _slug(value):
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or "feature"


def render_brief(idea, base_commit):
    title = idea["title"]
    tags = idea.get("tags", [])
    tag_text = ", ".join(tags) if tags else "Not supplied"
    return f"""# {title}

> **DRAFT — planning artifact only.** This document is not an implementation,
> executable task package, or validation result. All proposed behavior must be
> checked against the pinned repository before implementation.

## Source context

- Repository: `pallets/click`
- Base commit: `{base_commit}`
- Proposed module or area: `{idea["module"]}`
- Behavior label: `{idea["behavior"]}`
- Tags: {tag_text}

## Objective

Develop a precise, user-visible feature proposal for **{title}** in the
identified Click module. The exact public API and behavior are intentionally
left for repository inspection and maintainer review; this brief does not
assume that the proposed API already exists.

## Scope to define

Before implementation, the task author must specify:

- The user problem this feature solves and a concrete usage example.
- The public API, signatures, defaults, and compatibility expectations.
- The observable behavior for normal, boundary, and invalid inputs.
- Error types and messages where errors are part of the contract.
- Interactions with existing Click contexts, commands, parameters, and types
  relevant to this feature.

## Acceptance criteria — author review required

- [ ] Define at least one minimal, reproducible usage example.
- [ ] Specify exact API signatures and expected outputs.
- [ ] Specify behavior for missing, invalid, and boundary inputs.
- [ ] Identify backward-compatibility requirements.
- [ ] Map every requirement to one or more deterministic tests.
- [ ] Confirm the proposal is genuinely new at the pinned base commit.

## Test plan to complete

- Feature tests: cover each finalized acceptance criterion and public behavior.
- Regression tests: demonstrate that existing related Click behavior is unchanged.
- Negative tests: cover invalid inputs and documented error behavior.
- Offline requirement: tests must not require network access or credentials.

## Open design questions

These questions must be answered before this brief can become an implementation
task:

1. Which exact public API should users call?
2. Which existing Click abstractions should own the behavior?
3. What are the compatibility and deprecation constraints?
4. Which edge cases and error contracts are observable and testable?

## Completion gate

Do not mark this proposal as a completed coding task until it has a reviewed
instruction, a working reference patch, feature and regression tests, and
successful independent validation. Harbor NOP/Oracle rewards must be reported
only after those runs actually execute.
"""


def write_task_briefs(ideas, output_dir, base_commit):
    """Write one clearly marked Markdown planning brief per selected idea."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    written = []
    for index, idea in enumerate(ideas, start=1):
        required = ("title", "module", "behavior")
        if not isinstance(idea, dict) or any(
            not isinstance(idea.get(key), str) or not idea[key].strip()
            for key in required
        ):
            raise ValueError(f"Idea {index} is missing required text fields: {required}")
        filename = f"click-feature-{index:02d}-{_slug(idea['title'])}.md"
        path = output_dir / filename
        path.write_text(render_brief(idea, base_commit), encoding="utf-8")
        written.append(path)
    return written
