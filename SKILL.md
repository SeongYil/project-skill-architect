---
name: project-skill-architect
description: Scaffold and maintain repository-scoped engineering skills (Tier 1-2 layouts, domain Hard Stop Gates, CLI verification contracts, and lessons-learned archives) for active software codebases. Use ONLY when setting up or refactoring a dedicated skill for a software, game, web, or CLI repository with runnable build/test commands. Do NOT use for saving brainstorming ideas as skills, general-purpose personal skills, or non-codebase task automation.
license: MIT
metadata:
  version: "2.0.0"
---

# Project Skill Architect

Meta-skill for architecting and maintaining compact, high-signal project skills across software, game, web, CLI, and data repositories. Focuses project skills strictly on **domain invariants, real risk gates, and runnable verification commands** while delegating generic coding habits to global rules.

## HARD STOP GATE

1. **Clarify Before Scaffolding:** Never generate or overwrite a project skill with silent assumptions. Gather missing intake facts (stack, true risk boundaries, verification commands, scale) and state defaults upfront.
2. **Tier Proportionality (`Tier 1` vs `Tier 2`):** Use single-file `Tier 1` (`SKILL.md` only) for focused repos and modular `Tier 2` (`SKILL.md` + `references/`) for multi-phase apps. Never inject `.skill-dev.json` edit locks or custom JSON blackboxes.
3. **Slim Boot & Domain-Only Scope:** Keep `SKILL.md <= 10KB` (`< 500` lines) and every `references/*.md <= 15KB` (1-level deep). Omit generic coding truisms; include only repo-specific architecture invariants, recurring pitfalls, and exact CLI gates.
4. **Token-Efficient English + Verbatim Domain Terms:** Write `SKILL.md` and `references/*.md` in concise English by default for token efficiency, while preserving domain-critical proper nouns, prompt literals, or target-language contracts verbatim. Keep user chat in the user's language.
5. **Zero Personal Paths & Audited Completion:** Use only repo-relative paths, env vars, or config files (zero personal paths or secrets), and pass Step 4's Verification Audit before finishing.

## Quick Commands (Show in user's language when invoked with no task or "help")

- **Scaffold Skill:** Analyze the repo and generate a `Tier 1` or `Tier 2` project skill.
- **Audit Skill:** Run the 4-point Verification Audit (size, portability, anti-ceremony proportionality, verifiability).
- **Add Rule / Log Lesson:** Record a repo convention or non-obvious regression root cause.
- **Split to Tier 2:** Refactor a growing `SKILL.md` (`> 8KB` or `350` lines) into `references/` playbooks.

## On-Demand Routing Table

Load **ONLY** the reference file needed for the current task:

| Situation / Phase | What It Covers | Load ONLY This File |
| :--- | :--- | :--- |
| **Scaffolding a Project Skill** | `Tier 1` / `Tier 2` directory layouts, `SKILL.md` skeletons, optional `staging -> output` add-on | `references/tier-templates.md` |
| **Gates, Testing & Maintenance** | Domain Hard Stop Gates, focused regression testing, deterministic CLI & Live SDK SSOT checks, failure archive, handoff | `references/qa-and-maintenance.md` |

## Steps

### Step 1: Minimal Intake Protocol (Plan)

Confirm these 4 items (infer from the repository first; ask only what is ambiguous):

1. **Identity & Stack:** Domain (web, API, game, CLI, ML/data), language/framework, and directory layout.
2. **True Risk & Cost Boundaries:** Paid APIs, destructive DB/file mutations, hardware/VRAM limits, golden fixtures, or production deploys requiring pre-approval.
3. **Runnable Verification Commands:** Exact test, typecheck, lint, determinism, or build commands defining "done".
4. **Scale (`Tier 1` vs `Tier 2`):** Single-module repo (`Tier 1`) vs multi-phase or full-stack codebase (`Tier 2`).

### Step 2: Select the Appropriate Tier

| Tier | Best For | Layout | Core Safeguards |
| :--- | :--- | :--- | :--- |
| **Tier 1 (Single-File)** | Utilities, libraries, CLIs, single-module services | `SKILL.md` (`<= 10KB`) | Domain Hard Stop Gate, Quick Commands, domain invariants, runnable Verification Contract |
| **Tier 2 (Modular)** | Full-stack apps, games, multi-phase or multi-subsystem repos | `SKILL.md` + `references/playbook-*.md` + `references/lessons-learned.md` (+ optional `dev-todo.md`) | On-demand 1-playbook routing (`<= 15KB` each), path-matched verify, failure archive, thread handoff |

- **Promotion Trigger:** Upgrade `Tier 1 -> Tier 2` only when `SKILL.md` exceeds **8KB (or 350 lines)**.

### Step 3: Draft Using the Compact Project Skill Contract (Implement)

Every generated project skill MUST include these 5 blocks without bureaucratic bloat:

1. **HARD STOP GATE:** Restrict strictly to high-impact hazards (paid APIs, destructive ops, hardware/VRAM safety, determinism/golden schemas, no auto-commit). Never ban creating automated tests, impose arbitrary test line caps, or promote temporary tool workarounds into permanent gates.
2. **Quick Commands:** Concise 3-4 bullet menu. Offer to log an entry in `lessons-learned.md` only after resolving a non-obvious, high-recurrence bug—never as repetitive boilerplate on trivial edits.
3. **Core Architecture & Domain Invariants (+ Routing Table in Tier 2):** Repo layout, non-obvious domain math/state contracts, and a routing table mapping each subsystem to one `references/playbook-*.md`.
4. **Focused Regression Testing & Contract Sync:**
   - **Autonomous Focused Tests:** Write or update permanent unit/integration tests whenever adding modules, changing contracts, or fixing bugs; avoid only redundant mock-echo or trivial getter tests.
   - **Full-Stack Sync & Pragmatic Migration:** Update coupled schemas, prompts, scripts, UI, and tests together. Remove dead code once callers migrate, while allowing explicit transitional adapters when protecting golden fixtures or saved data.
5. **Verification Contract & Git Hygiene:** Path-matched deterministic CLI commands (`exit code 0`), verbose logs routed to gitignored `logs/` files when noisy, relative paths only, and copy-pasteable Git commit commands instead of auto-committing.

### Step 4: Verification Audit (Verify)

Confirm all 4 checks pass before reporting completion:

1. **Size & Structure:** Valid YAML frontmatter (`name`, `description`), `SKILL.md <= 10KB` (`< 500` lines), `HARD STOP GATE` near top, and every `references/*.md <= 15KB`.
2. **Portability:** `0` personal absolute paths, `0` hardcoded secrets, `0` machine-locked assumptions.
3. **Anti-Ceremony Proportionality:** No test-creation bans, no arbitrary test line-budget gates, no `.skill-dev.json` edit locks, and no redundant generic coding essays.
4. **Verifiability:** Every key invariant maps to a concrete, runnable CLI check or measurable pass criterion.
