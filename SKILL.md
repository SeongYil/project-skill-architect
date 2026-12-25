---
name: project-skill-architect
description: Scaffold and maintain repository-scoped engineering skills (Tier 1-3 layouts, Hard Stop Gates, CLI test contracts, and lessons-learned archives) for active software codebases. Use ONLY when setting up or refactoring a dedicated skill for a software, game, web, or CLI repository with runnable build/test commands. Do NOT use for saving brainstorming ideas as skills, general-purpose personal skills, or non-codebase task automation.
license: MIT
metadata:
  version: "1.1.0"
---
# Project Skill Architect

Meta-skill for architecting, generating, and evolving portable project-specific skills across software, game, web, CLI, and automation repositories. Combines disciplined engineering execution (Plan-Implement-Verify, minimal diffs, anti-bloat test gates) with scalable pipeline architecture (Hard Stop Gates, 2-stage slim boot, workspace isolation, and failure archives).

## HARD STOP GATE (Absolute Pre-Flight & Execution Checklist)

1. **Clarify Before Scaffolding:** Never generate or overwrite a project skill with silent assumptions. Collect the minimal intake inputs (project type, stack, risk/cost boundaries, and verifiable checks) and state all defaults explicitly before writing files.
2. **Tier Proportionality (Keep It Simple):** Match the skill tier to actual project complexity. Never force Tier 3 (2-stage dev boot, edit locks, workspace isolation) onto a simple script or single-module repo.
3. **Slim Boot & Reference Size Contract:** Keep `SKILL.md <= 10KB` (under 500 lines) and cap every individual `references/*.md` file at `<= 15KB` (split by phase or feature if exceeded to prevent context rot).
4. **Auto-English Skill Authoring:** Because users do not manually edit skill files, automatically author and update all generated `SKILL.md` and `references/*.md` files in concise **English** (even when the user discusses requirements in Korean or another language) to maximize token efficiency and stay safely below compaction limits. Keep user-facing chat summaries and questions in the user's language.
5. **Zero Hardcoded Personal Paths:** Generated skills must use project-relative paths, environment variables, or config files. Never embed user-specific absolute paths or secrets.
6. **Verifiable Check Before Completion:** Every generated skill must pass the 4-point Verification Audit (Step 4) before reporting completion.

## Quick Commands (Show in user's language when invoked with no task or "help")

- **Scaffold Skill:** Start intake and generate a Tier 1-3 project skill for the current repo.
- **Audit Skill:** Run the 4-point Verification Audit (size, portability, tier proportionality, verifiability).
- **Add Dev Rule / Log Lesson:** Append a new rule or failure root cause to the target skill's references.
- **Upgrade Tier:** Split a growing `SKILL.md` (`> 8KB`) into modular `references/` playbooks.
- **Sync Template:** Compare a project skill's `metadata.template_version` with `CHANGELOG.md` and merge only new template deltas while preserving project-specific rules.

## On-Demand Routing Table

Load **ONLY** the reference file needed for the current task:

| Situation / Phase | What It Covers | Load ONLY This File |
| :--- | :--- | :--- |
| **Scaffolding a New Project Skill** | Tier 1 / 2 / 3 layouts, 2-stage boot, Quick Commands, activity blackbox, `SKILL.md` skeletons | `references/tier-templates.md` |
| **Designing Gates & Test Contracts** | Domain Hard Stop Gates, test pre-approval, path-aware verify, live SDK SSOT, deterministic CLI QA | `references/gate-and-qa-patterns.md` |
| **Evolving & Maintaining Skills** | Git versioning, `Sync Template`, `.skill-dev.json` lock & `dev_skills`, TODO queue, full-stack sync, failure archive, rotation | `references/skill-maintenance.md` |

## Steps

### Step 1: Minimal Intake Protocol (Plan)

Before drafting a new project skill, gather or confirm these 4 items (infer what is already visible in the repo, ask only what is missing):

1. **Project Identity & Stack:** Domain (web app, backend API, game prototype, CLI, data pipeline), primary language/framework, and repo root structure.
2. **Risk & Cost Boundaries (for Hard Stop Gates):** Paid APIs, destructive DB/file operations, production deploys, or irreversible state changes that require explicit user confirmation.
3. **Objective Verification Commands:** Exact test, lint, build, or smoke-test commands (e.g., `pytest`, `npm test`, `tsc --noEmit`) that define "done".
4. **Expected Lifespan & Scale:** Single-purpose tool (Tier 1), multi-module app (Tier 2), or reusable engine + multi-workspace pipeline (Tier 3).

### Step 2: Select the Appropriate Tier

| Tier | Best For | Structure | Built-In Safeguards |
| :--- | :--- | :--- | :--- |
| **Tier 1 (Lightweight)** | Single-repo utilities, small libraries, focused scripts | `SKILL.md` only (`<= 10KB`) | Hard Stop Gate, Quick Commands, Plan->Implement->Verify, test pre-approval |
| **Tier 2 (Modular)** | Full-stack apps, games, multi-phase engineering projects | `SKILL.md` + `references/playbook-*.md` + `references/lessons-learned.md` (+ optional `dev-todo.md`) | On-demand routing, contextual hints, phase playbooks (`<= 15KB` each), path-aware verify, thread rotation |
| **Tier 3 (Full Pipeline)** | Reusable engines, code/asset generators, multi-workspace platforms | Tier 2 + `scripts/` (read-only engine, audit CLIs & invariant tests) + `assets/` + `works/` (isolated + blackbox logs) + `.skill-dev.json` | 2-stage dev boot (`dev_skills`), edit lock, boot TODO queue, Staging->Promotion, automated invariant QA gate |

- **Tier 1 -> Tier 2 Promotion Trigger:** When a Tier 1 `SKILL.md` grows past **8KB (or 350 lines)**, refactor detailed workflows into `references/` and upgrade to Tier 2.

### Step 3: Draft Using the Universal Contract (Implement)

Every generated software project skill MUST be written in English and include these 6 blocks:

1. **HARD STOP GATE:** Explicit list of actions requiring user pre-approval plus mandatory post-change verification before advancing.
2. **Discoverability (`Quick Commands` + Contextual 1-Line Hints):** Include a short `Quick Commands` list (shown when invoked with no task or `"help"`) plus contextual 1-line offers after key moments (e.g., offer to log a resolved bug to `lessons-learned.md` or record an agreed convention in `playbook-dev.md`) so third-party users never need to memorize commands.
3. **On-Demand Routing (Tier 2+):** Table mapping task types to exactly ONE reference playbook (`<= 15KB`) to survive context compaction.
4. **Engineering Loop (`Plan -> Implement -> Verify`):**
   - State assumptions and clarify ambiguities before editing.
   - **Test Code Pre-Approval & Anti-Bloat:** Never create new test files or permanent test functions without explicit user pre-approval (propose target, reason, and line budget first); default to existing suites + disposable ephemeral checks deleted pre-commit.
   - Make minimal, intentional diffs; avoid speculative abstraction.
   - **Full-Stack Sync & Zero Legacy Shims:** When contracts, schemas, or defaults change, grep and update all coupled prompts, scripts, UI copy, and tests together; delete retired shims/aliases immediately.
   - Clean up only temporary artifacts created by the current change.
5. **Verification Contract:** Path-aware CLI commands (no auto-commit; provide a ready-to-run commit command), deterministic CLI validators before agent vision, live SSOT checks for fast-moving SDKs/APIs, and non-negotiable invariants.
6. **Evolution, Git Versioning & Portability:** Relative paths only; manage versions internally with Git (`metadata.version`, `vX.Y.Z` tags, `CHANGELOG.md`, LF `.gitattributes`, no auto-commit/push); stamp `metadata.template` & `metadata.template_version` for `Sync Template`; log root causes in `references/lessons-learned.md` and keep `Do NOT Regress` guardrails.

### Step 4: Verification Audit (Verify)

Never mark a newly created or updated project skill as complete until all 4 checks pass:

1. **Size, Language & Structure Check:** `SKILL.md` has valid YAML frontmatter (`name`, `description`), is written in English, stays `<= 10KB` (under 500 lines), places `HARD STOP GATE` near the top, and every `references/*.md` file is `<= 15KB`.
2. **Portability Check:** 0 personal absolute paths, 0 hardcoded credentials, 0 leaked machine-specific assumptions.
3. **Proportionality Check:** Tier matches project complexity. No unused `works/` or `.skill-dev.json` pipeline boilerplate in Tier 1-2 projects.
4. **Verifiability Check:** Contains concrete, runnable verification commands or objective pass criteria (no vague "make sure it works"). For Tier 3 skills, encode Checks 1-3 into an automated invariant test (e.g., `test_skill_portability_and_invariants`) enforced before release tags.

If any check fails, fix the skill files and re-run the audit before reporting.

## Gotchas

- **Over-engineering Tier 1 projects:** Adding `works/`, `.skill-dev.json`, and multi-stage audit pipelines to a 3-file script creates friction that causes users to bypass the skill.
- **Reference ballooning:** Moving everything out of `SKILL.md` into one massive 35KB playbook recreates context rot. Keep each `references/*.md` file `<= 15KB`.
- **Burying the Hard Stop Gate:** If critical safety rules sit at the bottom of a long file, context compaction will drop them. Always keep them at the top.
- **Vague verification criteria:** Instructions like "test thoroughly" fail in practice. Always bind completion to exact commands or measurable checks.
