import re


def toks(s):
    return set(re.findall(r"[a-z0-9]+", str(s).lower()))


def jaccard(a, b):
    x, y = toks(a), toks(b)
    return len(x & y) / len(x | y) if x | y else 0.0


def _idea_text(item):
    tags = item.get("tags", [])
    if not isinstance(tags, list):
        tags = []
    return str(item.get("title", "")) + " " + " ".join(map(str, tags))


def select_diverse(items, count=5, threshold=0.55):
    if count < 1:
        raise ValueError("count must be at least 1")
    if not 0 <= threshold <= 1:
        raise ValueError("threshold must be between 0 and 1")

    chosen, modules, behaviors = [], set(), set()
    for item in items:
        if not isinstance(item, dict):
            continue
        module = str(item.get("module", "")).strip().casefold()
        behavior = str(item.get("behavior", "")).strip().casefold()
        if not module or not behavior or module in modules or behavior in behaviors:
            continue

        text = _idea_text(item)
        if any(jaccard(text, _idea_text(existing)) >= threshold for existing in chosen):
            continue

        chosen.append(item)
        modules.add(module)
        behaviors.add(behavior)
        if len(chosen) == count:
            return chosen

    raise ValueError(
        f"Only {len(chosen)} diverse ideas; expected {count}. "
        "Increase the candidate pool or improve idea diversity; do not "
        "lower quality checks merely to force selection."
    )
