# Tier Templates & Directory Layouts

Use this reference when scaffolding a new software project skill. Choose the lowest tier that satisfies the project's real complexity.

## Tier 1: Lightweight (Single-File)

**Use when:** Small utility, CLI tool, single-service repo, or focused prototype.

**Layout:**

```text
<skill-name>/
└── SKILL.md   (<= 10KB)
```

**Skeleton (`SKILL.md`):**

```markdown
---
name: <project-skill-name>
description: <What the project is and exact triggers for when to load this skill.>
metadata:
  version: "1.0.0"
  template: "project-skill-architect"
  template_version: "1.0.0"
---

# <Project Name> Skill

## HARD STOP GATE
1. Never run destructive commands, paid API calls, or production pushes without explicit user approval.
2. Never create new test files or permanent test functions without explicit user pre-approval (propose target, reason, and line budget first).
3. Run `<exact_verify_command>` after every change and inspect the output before reporting completion.

## Quick Commands (Show in user's language when invoked with no task or "help")
- `Verify` / `감사 실행` — Run `<exact_verify_command>` and report pass/fail status.
- `Add Rule` / `지침 추가` — Record an agreed coding rule or invariant in this skill.
- `Handoff` / `핸드오프` — Summarize current state + 3-line starter prompt for a new thread.

## Contextual Action Hints (1-Line Post-Task Offers)
- After agreeing on a new project convention or workflow rule, offer in 1 line to record it in this skill.

## Engineering Loop (Plan -> Implement -> Verify)
1. Clarify ambiguous requirements and state assumptions before editing.
2. Default to existing test suites + disposable ephemeral checks (deleted pre-commit) before fixing.
3. Keep diffs minimal; do not refactor untouched code, add single-use abstractions, or leave legacy shims.
4. Clean up only temporary artifacts created by your own changes.

## Verification Contract
- Lint / Typecheck: `<cmd>`
- Unit / Integration Test: `<cmd>`
- Build / Smoke Check: `<cmd>`
```

---

## Tier 2: Modular (Multi-Phase / Multi-Module)

**Use when:** Full-stack web app, game project, backend + frontend monorepo, or multi-stage workflow.

**Layout:**

```text
<skill-name>/
├── SKILL.md                        (<= 10KB, boot + routing only)
└── references/
    ├── playbook-dev.md             (local dev, coding conventions, PR/commit rules)
    ├── playbook-deploy-or-ops.md   (release, migration, or domain-specific phase)
    ├── dev-todo.md                 (optional: P0->P1->P2 queue + Do-Not-Regress guardrails)
    └── lessons-learned.md          (root-cause archive of past regressions)
```

**Additional `SKILL.md` Sections (on top of Tier 1):**

- **On-Demand Routing Table:** Maps each task type to exactly ONE file in `references/`.
- **Expanded `Quick Commands` + Contextual 1-Line Hints:**
  - Add `Log Lesson` / `레슨 저장` (append root cause to `references/lessons-learned.md`) and `Add Rule` / `지침 추가` (append agreed convention to `references/playbook-dev.md`).
  - After resolving a non-trivial bug, regression, or QA false-positive, append a 1-line offer (in the user's language) to archive it in `references/lessons-learned.md`.
  - After agreeing on a new coding convention or team rule, append a 1-line offer to record it in `references/playbook-dev.md`.
- **Path-Aware Verify & No Auto-Commit:** Run only the suites matching changed paths; report a single ready-to-run commit command instead of auto-committing.
- **Thread Rotation Rule:** Propose starting a fresh thread after context compaction, 4+ heavy iteration rounds, or a major phase pivot.

---

## Tier 3: Full Pipeline (Engine + Isolated Workspaces)

**Use when:** Reusable generator, asset/data pipeline, or multi-project platform where engine integrity must be protected from daily production work.

**Layout:**

```text
<skill-name>/
├── SKILL.md                                  (<= 10KB, boot + gates + routing)
├── .skill-dev.json                           ({"allow_skill_edit": false, "dev_skills": []})
├── scripts/                                  (read-only engine CLIs, audit scripts & tests)
│   └── tests/
│       └── test_skill_invariants.py          (automated size, naming & portability gate)
├── references/                               (1-level-deep playbooks, <= 15KB each)
│   ├── playbook-phase1.md
│   ├── playbook-phase2.md
│   ├── skill-dev-rules.md                    (Stage-2 dev invariants; dev mode ONLY)
│   ├── skill-dev-todo.md                     (Turn-1 P0->P2 queue + Do-Not-Regress guardrails)
│   └── lessons-learned.md
├── assets/                                   (optional static templates, schemas, lookup tables)
└── works/                                    (isolated per-project workspaces)
    └── <workspace_name>/
        ├── workspace.json                    (current phase, locked versions, state)
        ├── recent_activity.json              (20-event relative-path blackbox: last_action/last_error)
        ├── failure_context.json              (auto-emitted on CLI failure; checked first on errors)
        ├── temp/YYYY-MM-DD/                  (staging candidates; STATUS_REJECTED.json on reject)
        └── promoted/                         (verified, status: fixed outputs only)
```

**Mandatory Tier 3 Invariants:**

1. **Edit Lock & 2-Stage Boot:** Production users (`allow_skill_edit: false`) load only operational docs and must not edit `SKILL.md`, `scripts/`, `references/`, or `assets/`. Stage-2 dev rules (`skill-dev-rules.md`), `skill-dev-todo.md`, and `.skill-dev.json` `dev_skills` boot ONLY when `"allow_skill_edit": true`.
2. **Staging -> Promotion:** Never write unverified outputs directly to `promoted/`. Always stage in `temp/`, run deterministic CLI audit scripts, and promote only after explicit verification.
3. **Fix the Pipeline, Not the Output:** When a systemic defect occurs, fix `scripts/`, pass engine tests, and re-run the pipeline rather than hand-patching a single output.
4. **Diagnostic Activity Blackbox:** Record sanitized relative-path events to `recent_activity.json` (`last_action`, `last_error`) and emit `failure_context.json` on failures (never print raw blackbox logs to stdout). Check these files first when diagnosing errors.
5. **Automated Skill Invariant Test Gate:** Enforce `SKILL.md <= 10KB` (`< 500` lines), `name == folder`, `references/*.md <= 15KB`, and `0` personal paths via an automated test (`test_skill_invariants.py`) before cutting release tags.
6. **Internal Git Versioning:** Track skill files in Git (`.gitignore` + `.gitattributes` LF rules), align `metadata.version` with release tags and `CHANGELOG.md`, and never auto-commit/push without user instruction.
