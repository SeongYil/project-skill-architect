# Hard Stop Gates, Verification Modes & Skill Maintenance

Practical QA and lifecycle patterns for keeping project skills sharp, verifiable, and low-friction.

## 1. Domain-Specific Hard Stop Gates

Reserve `HARD STOP GATE` strictly for actions with real cost, data-loss, hardware, or determinism risk:

| Domain | Require User Pre-Approval For | Automated Post-Change Check |
| :--- | :--- | :--- |
| **Web / Full-Stack** | DB migrations, auth/permission changes, paid third-party APIs, production deploys | `typecheck` + targeted contract/test check + `build` |
| **Backend / Data / SLM** | Destructive SQL/file ops, paid cloud compute/LLM calls, overwriting golden datasets | Schema/contract audit CLI (`StrictInt`, GBNF parity) |
| **Game / Asset Pipeline** | Breaking save/golden schemas, core tick/math rewrites, paid asset generation (`exit 3`) | Sub-2s drift/contract check + headless sim or raw QA CLI |
| **CLI / Local Hardware** | Host OS `PATH`/registry edits, batch deletes, VRAM/GPU unsafe flags, force-push | `--check` / `--dry-run` validation + exit code `0` |

## 2. Two Verification Modes: `Speed Mode` vs `Standard Suite`

Match the repository's explicit speed vs test-suite policy rather than forcing one dogma everywhere:

- **Speed Mode (`Explicit-Only Test Suites`):** Used in high-iteration local SLM, simulation, or asset-pipeline repos. Every edit runs a `<2s` stdlib contract/drift/compile gate (`check_code_contract.py`, `harness.py verify --suite smart`); full `pytest`/`vitest` suites run only when explicitly requested by the user.
- **Standard Mode (`Focused Regression Tests`):** Add or update focused unit/integration tests when introducing modules, changing contracts, or fixing bugs; skip trivial getter or mock-echo tests.
- **Clean Ephemeral Scratch Files:** Delete one-off diagnostic dumps or temp repro scripts (or confine them to gitignored `temp/` / `logs/`) before completion.

## 3. Structural Encoding (`/correct` & `/no-prose`) & Premise Discipline

1. **Encode Lessons in Structure First:** When the same agent mistake happens twice, fix it at the highest deterministic layer:
   - **Layer 1:** Types & Schemas (for example, `StrictInt`, enum cascades, hash-gated sidecars)
   - **Layer 2:** Fast Contract / Lint CLI (`<2s` AST, regex, or byte-parity check)
   - **Layer 3:** Automated test or simulation gate
   - **Layer 4:** Prose bullet in `SKILL.md` or `lessons-learned.md` (last resort only; delete prose once Layer 1-3 enforces it)
2. **2-Strike Premise Gate (`attack-the-premise`):** When two fixes sharing one assumption fail the same gate, halt code patching and run a minimal diagnostic to falsify the premise first.
3. **Explain the Number (Anti-Proxy Metric Guard):** Before trusting an improved metric (`100%` border pass, `quant_gate_passed`, speedup `%`), verify what limits it and confirm it did not pass via degenerate output (clumped pixels, repetitive safe tokens, or skipped branches).

## 4. Dual-Cockpit (`Gemini App` ⇄ `Antigravity`), `logs/` Hygiene & Live SDK SSOT

1. **Dual-Cockpit File Bus (Optional):** For repos splitting planning/adversarial QA (`Gemini App`) from surgical code execution (`Antigravity`), keep working coding agents on `--blind` 3-line receipts + concise `work_order.md` (`<= 120` lines) while reserving full prose/sample bundle inspection and cross-run `diff` review for `Gemini App`.
2. **Quiet Stdout + Detailed `logs/`:** Write verbose tracebacks or QA scorecards to gitignored `logs/` or immutable run bundles, emitting concise pass/fail summaries to console stdout.
3. **Live SDK SSOT Check:** Before coding against fast-moving external SDKs, verify signatures against official docs or local installed package introspection rather than stale memory.

## 5. Failure Archive (`lessons-learned.md`) & Thread Handoff

- **High-Signal Failure Archive:** Log only non-obvious root causes that cannot yet be enforced by a CLI check, using three concise fields (`Symptom`, `Root Cause`, `Rule / Fix Added`). Prune entries once promoted to code gates or when subsystems are retired.
- **Portable Git & Path Hygiene:** Keep every skill file free of user-home absolute paths and secrets, keep `SKILL.md <= 10KB` and `references/*.md <= 15KB`, and never auto-push.
- **Context-Driven Thread Handoff:** On milestone close or heavy context accumulation, update `dev-todo.md` (if used), release active thread lanes (if used), and provide ready-to-run Git commands plus a concise next-thread starter prompt.
