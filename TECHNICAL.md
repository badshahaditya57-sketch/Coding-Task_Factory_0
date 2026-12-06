# Technical Design

## Design
Python 3.10+, PyYAML, pytest, Git, Docker, Harbor. Pipeline stages are isolated modules: repository analysis, ideation, diversity selection, generation, quality gates, Harbor adapter, validation, mutation and reporting. Provider interface supports OpenAI, Anthropic and deterministic mock. API keys are read only from environment variables.

## Commit integrity
`scripts/resolve_commit.sh` clones/fetches Click, resolves the latest stable numeric release tag (or `CLICK_TAG`), records the full SHA-1 in `config.yaml`, installs editable and runs upstream pytest. Pipeline checks checkout HEAD equals configured commit.

## Diversity
Candidate selection requires unique module and behavior tags and rejects high token-set Jaccard overlap. The LLM prompt explicitly excludes bug fixes, renames and cosmetic changes. A future semantic judge can augment this deterministic gate.

## Harbor assumptions
The task package includes the documented Harbor files plus requested `solution.patch` and SWE-bench-style test lists. Repository URL, full base commit and BSD-3-Clause license are stored as custom fields in Harbor’s free-form `[metadata]` table. `solve.sh` applies the patch. The verifier writes `/logs/verifier/reward.txt`; any regression failure forces zero, otherwise reward is passing feature tests / total feature tests. Missing reward indicates infrastructure failure. CLI flags are checked at runtime against `harbor run --help`.

## Quality gates and limitations
Instructions must define all tested behavior; tests must be offline and credential-free; patches must apply; fail-to-pass must fail on base and pass with solution; pass-to-pass must pass both. Harbor NOP and Oracle are the definitive checks. Mutation operators are best-effort probes and scores are only reported when executed. Bundled samples are unverified until regenerated from a real resolved commit. No benchmark score is invented.

## Disclosure
This scaffold was authored with OpenAI ChatGPT (GPT-6) assistance. Runtime models are configurable OpenAI/Anthropic APIs; exact model IDs, provider, seed and temperature are recorded in each run's metadata. Git, Docker, pytest and Harbor are execution tools.
