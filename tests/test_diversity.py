import pytest

from task_factory.diversity import jaccard, select_diverse


def test_jaccard_identical():
    assert jaccard("alpha beta", "alpha beta") == 1


def test_diversity_selects_unique():
    ideas = [
        {"title": "one", "module": "m1", "behavior": "b1", "tags": ["a"]},
        {"title": "two", "module": "m2", "behavior": "b2", "tags": ["b"]},
    ]
    assert len(select_diverse(ideas, 2, .9)) == 2


def test_same_module_rejected():
    ideas = [
        {"title": "one", "module": "m", "behavior": "b1", "tags": ["a"]},
        {"title": "two", "module": "m", "behavior": "b2", "tags": ["b"]},
    ]
    with pytest.raises(ValueError):
        select_diverse(ideas, 2, .9)


def test_invalid_threshold_rejected():
    with pytest.raises(ValueError, match="threshold"):
        select_diverse([], 1, 1.1)
