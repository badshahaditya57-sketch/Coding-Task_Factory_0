import json

from .diversity import select_diverse

SYSTEM = (
    "You are a senior Click maintainer. Propose net-new feature development "
    "only; do not propose bug fixes, renames, cosmetic changes, or security "
    "work. Return a JSON array. Each item must contain title, module, "
    "behavior, and tags."
)


def ideate(provider, context, n=10, k=5, threshold=0.55):
    prompt = (
        f"Feature ideation: propose {n} distinct Click features as a JSON array. "
        "Each item must have title, module, behavior, tags. Make modules and "
        "behaviors distinct, grounded in the repository context, and avoid "
        f"overlapping proposals. Repository context: {context}"
    )
    raw = provider.complete(SYSTEM, prompt)
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Provider returned invalid JSON for feature ideation: {exc}") from exc

    if not isinstance(data, list):
        raise ValueError("Expected JSON candidate array")
    valid = []
    for index, item in enumerate(data):
        if not isinstance(item, dict):
            continue
        if not all(isinstance(item.get(key), str) and item[key].strip()
                   for key in ("title", "module", "behavior")):
            continue
        tags = item.get("tags", [])
        if not isinstance(tags, list) or not all(isinstance(tag, str) for tag in tags):
            continue
        valid.append(item)

    if len(valid) < k:
        raise ValueError(
            f"Provider returned only {len(valid)} valid ideas; {k} are required."
        )
    return valid, select_diverse(valid, k, threshold)
