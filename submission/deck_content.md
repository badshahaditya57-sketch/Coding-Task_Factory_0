# Slide 1 — Innodata Coding Task Factory
Automated generation of five diverse, reproducible feature-development tasks from pallets/click.

# Slide 2 — Problem
Manual task authoring is slow; similar prompts weaken benchmark diversity; vague requirements cause false failures; plausible patches do not prove correctness.

# Slide 3 — Approach
Resolve a stable release and verify upstream tests; analyze APIs/tests; ideate ten candidates; select five distinct behaviors; generate instruction, patch and tests; bounded repair loop.

# Slide 4 — Architecture
Repository → analysis → LLM ideation → diversity gate → task generation → quality gates → Harbor → mutation probes → evidence report. Providers: OpenAI, Anthropic and mock.

# Slide 5 — Validation matrix
| Check | Required |
|---|---:|
| Upstream baseline | Pass |
| NOP | 0.0 |
| Oracle | 1.0 |
| Regression tests | 100% pass |
| Feature tests with patch | 100% pass |
| Network/credentials | Not required |

Bundled examples are unverified starters. Add actual Harbor results after execution; never invent scores.

# Slide 6 — Task variation and mutation
Five intended behavior areas: context defaults, option validation, help layout, parameter parsing and shell completion. Mutations probe boolean branches and return values; report a score only after executing mutations.

# Slide 7 — Demo and next steps
Resolve commit → generate → NOP/Oracle → mutation evidence → report. Improve semantic judging, broaden mutation operators and add validated task packs.
