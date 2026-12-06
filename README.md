# Innodata AI Hackathon — Coding Task Factory

A Python pipeline prototype for analyzing the `pallets/click` repository, proposing distinct feature-development ideas, creating offline planning briefs, generating task packages through an LLM provider, and requesting Harbor NOP/Oracle validation.

## Current verification status

- Click baseline: verified locally at commit `cf19179e8e2fd54c601378cec9e0d21bb12b6fb1` (Click 8.5.1).
- Baseline test result observed in the development environment: `2356 passed, 102 skipped, 1 xfailed`; 31,000 tests were deselected by the repository's pytest configuration.
- Repository analysis and mock ideation: locally exercised.
- Offline planning briefs: generated from selected ideas as explicitly unverified drafts. They are planning aids, not implementation patches, executable task packages, or validation evidence.
- Actual task generation: requires a configured OpenAI or Anthropic API key.
- Harbor/Docker: not executed in the current Windows environment. Do not describe tasks as Harbor-validated until NOP and Oracle runs actually complete.

## Setup (PowerShell)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install -e .
```

The Click clone and baseline must match `config.yaml`. The included configuration points to Click 8.5.1 and the verified commit above. If you change the repository version, resolve and test a new real commit; never invent a hash.

## Run offline analysis, ideation, and planning

```powershell
task-factory analyze
task-factory generate
pytest -q
```

With `llm.provider: mock`, `generate` proposes ten ideas, selects five diverse ideas, and writes five Markdown planning briefs under the run's `task_briefs/` directory. Each brief includes source context, scope questions, acceptance-criteria prompts, a test plan, and an explicit draft/unverified warning. It does not create solution patches or claim task correctness.

## Generate actual task packages

Set a real provider and key in the same PowerShell session:

```powershell
$env:LLM_PROVIDER = "openai"
$env:OPENAI_API_KEY = "YOUR_REAL_KEY"
task-factory generate
```

Or use Anthropic:

```powershell
$env:LLM_PROVIDER = "anthropic"
$env:ANTHROPIC_API_KEY = "YOUR_REAL_KEY"
task-factory generate
```

Never commit API keys or `.env` files. Review every generated instruction, patch, test, and base commit. LLM output is untrusted and may be incorrect.

## Harbor validation

Install the required Harbor 0.25.x release and a working Docker engine, then check the CLI:

```powershell
task-factory harbor-check
task-factory validate
```

Validation must show NOP reward `0.0` and Oracle reward `1.0` for each task. If Harbor or Docker is unavailable, report validation as not run. A generated task directory or a passing unit test is not equivalent to official Harbor validation.

## Project limitations

- Mutation probes are currently generated as diagnostics; they are not executed, so mutation score remains unavailable.
- The pipeline does not claim a completed automatic repair loop.
- The bundled task directories are unverified starter examples, not completed benchmark tasks.
- Mock mode is limited to ideation and offline planning; implementation task generation requires a real provider.
