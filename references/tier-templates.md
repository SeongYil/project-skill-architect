# Tier Templates & Directory Layouts

Choose the simplest layout (`Tier 1` or `Tier 2`) that fits the repository's real complexity.

## Tier 1: Single-File (`SKILL.md` Only)

**Use when:** CLI tool, library, single-service backend/frontend, or focused prototype (`SKILL.md <= 8-10KB`).

```text
.agents/skills/<skill-name>/
└── SKILL.md   (<= 10KB)
```

**Skeleton (`SKILL.md`):**

```markdown
---
name: <project-skill-name>
description: <Project scope and exact trigger conditions. Include negative triggers if needed.>
metadata:
  version: "1.0.0"
---

# <Project Name> Skill

## HARD STOP GATE
1. **Risk & Cost Guard:** Never invoke paid external APIs, destructive DB/file commands, or production deploys without explicit user approval.
2. **Domain Invariant Guard:** <Key non-negotiable domain rule, e.g., integer-only math, schema compatibility, or hardware budget.>
3. **Local Verify & No Auto-Commit:** Run path-matched verification commands before reporting completion, and never auto-commit.

## Quick Commands (Show in user's language when invoked with no task or "help")
- **Verify:** Run `<exact_verify_command>` and report results.
- **Add Rule:** Record an agreed domain convention in this skill.
- **Handoff:** Summarize state + ready-to-run commit command + next-thread starter prompt.

## Core Architecture & Domain Invariants
- **Layout:** `<key relative directories and entrypoints>`
- **Invariants:** `<2-4 high-signal architectural rules unique to this codebase>`

## Verification Contract
- **Typecheck / Lint:** `<cmd>`
- **Automated Tests:** `<cmd>` (add/update focused regression tests with behavior changes or bug fixes)
- **Build / Smoke Check:** `<cmd>`
```

## Tier 2: Modular (`SKILL.md` + `references/`)

**Use when:** Full-stack app, game engine, or multi-phase repository where domain specs exceed `8KB` (`350` lines).

```text
.agents/skills/<skill-name>/
├── SKILL.md                        (<= 10KB: gates, core invariants, routing, verify gates)
└── references/                     (1-level deep, each file <= 15KB)
    ├── playbook-<subsystem-a>.md   (subsystem architecture, formulas, edge cases)
    ├── playbook-<subsystem-b>.md   (UI/API/deployment or phase-specific rules)
    ├── lessons-learned.md          (root-cause archive of non-obvious regressions)
    └── dev-todo.md                 (optional: cross-thread milestone state & handoff log)
```

**Tier 2 Routing Rules:**

- Map each subsystem or phase in `SKILL.md` to **one** `references/playbook-*.md` file so agents load only what the active task needs.
- Keep `SKILL.md` stable across milestones; track active session progress and rolling handoffs inside `references/dev-todo.md` when multi-thread continuity is needed.
- **Optional Generator / Asset Pipeline Add-On:** If the repo builds generated assets or data artifacts, validate candidates in a gitignored staging directory (`tmp/` or `logs/`) via deterministic CLI checks before promoting outputs to tracked directories—no `.skill-dev.json` edit lock or custom blackbox JSON files required.
