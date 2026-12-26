# Hard Stop Gates, Focused Testing & Skill Maintenance

Practical QA and lifecycle patterns for keeping project skills sharp, verifiable, and low-friction.

## 1. Domain-Specific Hard Stop Gates

Reserve `HARD STOP GATE` strictly for actions with real cost, data-loss, hardware, or determinism risk:

| Domain | Require User Pre-Approval For | Automated Post-Change Check |
| :--- | :--- | :--- |
| **Web / Full-Stack** | DB migrations, auth/permission changes, paid third-party APIs, production deploys | `typecheck` + targeted unit/integration tests + `build` |
| **Backend / Data / ML** | Destructive SQL/file ops, paid cloud compute/LLM calls, overwriting golden datasets | Schema/contract audit CLI + offline unit suite |
| **Game / Simulation** | Breaking save/golden schemas, core tick/math model rewrites, paid asset APIs | Determinism check + headless simulation + unit suite |
| **CLI / Local Hardware** | Host OS `PATH`/registry edits, batch deletes, VRAM/GPU unsafe flags, force-push | `--check` / `--dry-run` validation + exit code `0` |

## 2. Focused Regression Testing (Anti-Fragile, Zero Pre-Approval Ceremony)

Never block engineers or agents from writing automated tests for new features or bug fixes:

- **Write Permanent Tests When Value Exists:** Add or update focused unit/integration tests whenever introducing a module, changing a public contract, or fixing a bug so regressions are caught automatically across future sessions.
- **Avoid Low-Signal Bloat Naturally:** Skip trivial getter tests, tautological mock-echo assertions, and arbitrary per-file line-count caps that incentivize deleting real assertions.
- **Clean Ephemeral Scratch Files:** Delete one-off diagnostic dumps or temp repro logs before completion while keeping genuine regression tests in the test suite.

## 3. Deterministic CLI Verification, `logs/` Hygiene & Live SDK SSOT

1. **Path-Matched CLI Checks First:** Map changed paths to fast deterministic CLI suites (`pytest`, `tsc --noEmit`, `audit_*.py`). Reserve visual/LLM inspection for UI layout checks or explicit qualitative reviews.
2. **Quiet Stdout + Detailed `logs/`:** When test suites or benchmarks produce long outputs, write full tracebacks/scorecards to gitignored `logs/` files and emit concise pass/fail summaries to console stdout to preserve context window budget.
3. **Live SDK SSOT Check:** Before coding against fast-moving external SDKs or APIs, verify signatures against official docs or local installed package introspection rather than relying on stale memory.

## 4. Contract Sync & Pragmatic Migration

- **Full-Stack Contract Sync:** When schemas, CLI flags, prompts, or defaults change, `grep` the codebase and update coupled backend, frontend, prompt, grammar, and test files together.
- **Pragmatic Deprecation:** Delete dead code and unused shims once all callers are migrated. When preserving golden benchmarks, saved games, or phased rollouts, explicit lightweight adapters are permitted until cutover completes.

## 5. Failure Archive (`lessons-learned.md`) & Thread Handoff

- **High-Signal Failure Archive:** Log only non-obvious, high-recurrence root causes in `references/lessons-learned.md` using three bullets (`Symptom`, `Root Cause`, `Rule / Fix Added`). Prune outdated entries if a subsystem is replaced.
- **Portable Git & Path Hygiene:** Keep every skill file free of user-home absolute paths and secrets, keep `SKILL.md <= 10KB` and `references/*.md <= 15KB`, and never run `git commit` or `git push` autonomously.
- **Context-Driven Thread Handoff:** When context compaction triggers, heavy iteration accumulates, or a major milestone closes, update `dev-todo.md` (if used) and provide **both** a ready-to-run `git add ... && git commit -m "..."` command and a concise next-thread starter prompt.
