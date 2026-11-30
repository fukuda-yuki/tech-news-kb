from collector.classify import classify
from collector.summarize import RawSummary


def raw(**overrides) -> RawSummary:
    values = dict(
        title_ja="t",
        summary_ja="s",
        key_points=["a", "b", "c", "d"],
        category="新機能・アップデート",
        technologies=[],
        new_technology_candidates=[],
    )
    values.update(overrides)
    return RawSummary(**values)


def test_aliases_become_canonical_names(taxonomy):
    c = classify(raw(technologies=["Copilot Chat", "visual studio code", "VS Code"]), taxonomy)
    assert c.technologies == ["GitHub Copilot", "VS Code"]


def test_unknown_values_are_dropped_and_recorded(taxonomy):
    c = classify(raw(category="未知のカテゴリ", technologies=["Rust", "Azure"]), taxonomy)
    assert c.categories == []
    assert c.technologies == ["Azure"]
    assert c.candidates == ["Rust"]


def test_candidates_exclude_known_technologies(taxonomy):
    c = classify(raw(new_technology_candidates=["Zig", "Anthropic", "Zig"]), taxonomy)
    assert c.candidates == ["Zig"]


def test_limits(taxonomy):
    techs = ["Azure", "C#", "Python", "TypeScript", ".NET", "MCP"]
    c = classify(raw(technologies=techs), taxonomy)
    assert len(c.technologies) == 5
    assert c.key_points == ["a", "b", "c"]
