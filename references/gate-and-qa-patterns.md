# Hard Stop Gate & QA Patterns (Software Domains)

Use this reference to populate concrete **HARD STOP GATE** rules and **Verification Contracts** based on the software project's domain.

## 1. Domain-Specific Hard Stop Gates

| Software Domain | Actions Requiring Explicit User Pre-Approval | Mandatory Post-Action Auto-Check |
| :--- | :--- | :--- |
| **Web / Full-Stack** | DB schema migrations, auth/permission changes, production deploys, third-party billing/API keys | `typecheck` + `lint` + `build` + key route smoke test |
| **Backend / API** | Breaking contract changes, destructive SQL (`DROP`/`TRUNCATE`), queue purges, infra/IaC apply | OpenAPI/schema diff + integration test suite |
| **Game Development** | Save-file schema changes, core physics/loop rewrites, paid generative asset API calls | Deterministic build/boot check + unit/simulation test + visual sanity check |
| **CLI / Automation** | File deletions, batch overwrites, git force-push, external webhook/email triggers | Dry-run flag (`--dry-run`) output inspection + exit code `0` check |
| **Data / ML Pipeline** | Paid cloud compute/API jobs, overwriting golden datasets, schema-breaking ETL changes | Row-count / null / schema audit script before promoting output |

## 2. Writing Objective Verification Contracts

Replace vague instructions with concrete, runnable checks:

- **Bad:** "Make sure the frontend works and has no errors."
- **Good:** "Run `npm run typecheck && npm test && npm run build`. Confirm 0 TypeScript errors and 100% test pass before reporting."

- **Bad:** "Check that the generated output looks right."
- **Good:** "Run `python scripts/audit_output.py --input <path>` and verify exit code `0`, `0` schema violations, and visually inspect the diff preview before promoting."

## 3. Deterministic CLI First & Dual-Layer Verification

Numeric or unit tests alone can miss structural or UX regressions, while routine LLM visual checks burn tokens unnecessarily:

1. **Deterministic CLI Validators Default:** On routine runs, execute deterministic CLI validators (`audit_*.py`, `qa_report.json`, lint/typecheck) and report exact metrics + output file links without invoking agent vision.
2. **Debug-Only Agent Vision & Human Sign-Off:** Reserve agent visual inspection for explicit pipeline-debugging requests. For UI, charts, or visual assets promoted to `fixed`, present concise diffs, screenshots, or rendered previews for explicit user confirmation.

## 4. Test Code Pre-Approval & Anti-Bloat Gate

Prevent sprawling, low-value test suites that slow down iteration:

- **Pre-Approval Required:** Never create new test files or add permanent test functions/cases without **explicit user pre-approval** (propose target file, reason, and estimated line count first).
- **Default Verification Loop:** Run existing project test suites plus disposable ephemeral repro scripts/checks (deleted before commit). Update existing assertions only when an approved contract change requires it.

## 5. Path-Aware Verify & No Auto-Commit

Keep verification fast and keep Git history under explicit user control:

- **Path-Aware Branching:** Map changed paths to targeted verification suites (e.g., frontend changes -> `npm test && npm run build`; backend/script changes -> `pytest`; pre-release tag -> full suite).
- **No Auto-Commit:** Never run `git commit` or `git push` autonomously. End every verified report with a single copy-pasteable commit command (e.g., `git commit -m "<summary>"` or `.\verify.bat commit "<summary>"`).

## 6. Live SSOT Verification Gate (External APIs & SDKs)

When editing integrations with fast-moving external APIs or SDKs, never rely on LLM parametric memory or stale notes. Verify live across three layers before writing code:

1. **Official Skill / Migration Guide:** Check any bundled or official SDK skill/changelog.
2. **Official Live Docs:** Query current API documentation for exact endpoints, parameters, and response schemas.
3. **Installed Package Introspection:** Inspect the actually installed library types/signatures locally (e.g., `python -c "import inspect, ..."` or `.d.ts` definitions) to confirm runtime compatibility.
