# 3:45 Demo Script

**0:00–0:25 — Goal:** Show that Track 1 needs five genuinely different feature tasks, not manually written prompts.

**0:25–0:55 — Base commit:** Run `make resolve-commit`; show stable release tag, full SHA, editable install and upstream pytest pass. Explain that failing baseline blocks generation.

**0:55–1:25 — Analysis and ideation:** Run `task-factory analyze`, then `task-factory generate`. Show repo context, candidate list and module/behavior diversity selection.

**1:25–2:05 — Package inspection:** Open `instruction.md`, `solution.patch`, feature/regression tests and task metadata. Explain that the coding agent receives only instruction.md.

**2:05–2:50 — Validation:** Run `task-factory validate`; show NOP 0.0 and Oracle 1.0 only when real results exist. Demonstrate CLI flag compatibility check.

**2:50–3:20 — Mutation/report:** Show mutation probes and JSON/Markdown report; explain unavailable scores honestly.

**3:20–3:45 — Evidence:** Run `bash scripts/collect_evidence.sh`; show `docs/validation/`. State which tasks are verified and which remain unverified.
