import json
import subprocess
from pathlib import Path

from .config import load_config
from .logging_utils import create_run_dir, get_logger
from .llm import create_provider
from .repo_analyzer import analyze
from .ideation import ideate
from .generator import generate_task
from .validator import validate_task
from .mutation import mutation_report
from .reporter import write_report
from .planner import write_task_briefs


def run_pipeline(stage="all", dry_run=False):
    config = load_config()
    run = create_run_dir()
    log = get_logger(run)
    provider = create_provider(config, dry_run)
    repo = Path(config["repo"]["path"])
    records = []

    if stage in ("analyze", "generate", "validate", "all") and not repo.exists():
        raise RuntimeError("Click clone missing; run the commit resolver first.")

    if stage in ("analyze", "all"):
        analysis = analyze(repo, run)
        log.info("Analysis: %s", analysis)

    if stage in ("generate", "all"):
        base = config.get("base_commit")
        if not base or len(base) != 40:
            raise RuntimeError("No verified 40-character base commit in config.yaml.")
        actual = subprocess.check_output(
            ["git", "-C", str(repo), "rev-parse", "HEAD"], text=True
        ).strip()
        if actual != base:
            raise RuntimeError(
                f"Checkout HEAD ({actual}) differs from config base_commit ({base})."
            )

        # Each CLI invocation has its own run directory. Analyze here rather
        # than silently falling back to a generic context on `generate`.
        analysis = analyze(repo, run)
        context = (run / "repo_context.md").read_text(encoding="utf-8")
        candidates, chosen = ideate(
            provider,
            context,
            config["pipeline"]["candidates"],
            config["pipeline"]["tasks"],
            config["pipeline"]["similarity_threshold"],
        )
        (run / "candidates.json").write_text(
            json.dumps(candidates, indent=2), encoding="utf-8"
        )
        (run / "selected_ideas.json").write_text(
            json.dumps(chosen, indent=2), encoding="utf-8"
        )

        if dry_run or config["llm"].get("provider") == "mock":
            brief_paths = write_task_briefs(chosen, run / "task_briefs", base)
            for index, (idea, brief_path) in enumerate(zip(chosen, brief_paths), 1):
                records.append({
                    "task_id": f"click-feature-{index:02d}",
                    "feature": idea["title"],
                    "module": idea["module"],
                    "behavior": idea["behavior"],
                    "tags": idea["tags"],
                    "status": "draft-brief-created",
                    "brief": str(brief_path.relative_to(run)),
                    "note": (
                        "Offline planning brief only. No implementation patch, "
                        "executable task package, or validation result was created."
                    ),
                })
            log.warning(
                "Mock/dry-run mode created planning briefs only; no task packages "
                "or validation claims were created."
            )
        else:
            for index, idea in enumerate(chosen, 1):
                task_id = f"click-feature-{index:02d}"
                destination = Path("tasks") / task_id
                generated = generate_task(
                    provider,
                    idea,
                    repo,
                    base,
                    destination,
                    config["pipeline"]["max_retries"],
                )
                patch_path = destination / "solution" / "solution.patch"
                records.append({
                    "task_id": task_id,
                    "feature": idea["title"],
                    "tags": idea["tags"],
                    **generated,
                    "mutation": mutation_report(patch_path.read_text(encoding="utf-8")),
                })

    if stage == "validate" and not dry_run and config["llm"].get("provider") != "mock":
        for task in sorted(Path("tasks").glob("click-feature-*")):
            if (task / "task.toml").exists():
                records.append({
                    "task_id": task.name,
                    "validation": validate_task(task, run),
                })

    write_report(run, records)
    (run / "run_metadata.json").write_text(
        json.dumps({
            "provider": config["llm"]["provider"],
            "dry_run": dry_run,
            "seed": config["pipeline"]["seed"],
            "temperature": config["pipeline"]["temperature"],
            "base_commit": config.get("base_commit"),
            "validation_scope": (
                "not_run" if dry_run or config["llm"].get("provider") == "mock"
                else "local_harbor_requested"
            ),
        }, indent=2),
        encoding="utf-8",
    )
    log.info("Report: %s", run / "report.md")
    return run
