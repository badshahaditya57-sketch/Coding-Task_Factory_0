import json
from pathlib import Path


def write_report(run, records):
    summary = {
        "task_count": len(records),
        "validated_count": sum(
            bool(item.get("validation", {}).get("passed")) for item in records
        ),
        "draft_brief_count": sum(bool(item.get("brief")) for item in records),
    }
    data = {"tasks": records, "summary": summary}
    Path(run, "report.json").write_text(json.dumps(data, indent=2), encoding="utf-8")

    lines = [
        "# Task Factory Report",
        "",
        f"Tasks or proposals: {summary['task_count']}",
        f"Draft planning briefs: {summary['draft_brief_count']}",
        f"Validated tasks: {summary['validated_count']}",
        "",
    ]
    for item in records:
        validation = item.get("validation", {})
        lines.extend([
            f"## {item['task_id']}",
            f"Feature: {item.get('feature', '')}",
            f"Status: {item.get('status', 'not specified')}",
            f"Tags: {item.get('tags', [])}",
            f"Planning brief: {item.get('brief', 'Not created')}",
            f"NOP: {validation.get('nop', {}).get('reward')}",
            f"Oracle: {validation.get('oracle', {}).get('reward')}",
            f"Retries: {item.get('retries', 0)}",
            f"Mutation score: {item.get('mutation', {}).get('mutation_score')}",
            "",
        ])
    Path(run, "report.md").write_text("\n".join(lines), encoding="utf-8")
    return data
