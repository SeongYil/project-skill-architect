---
name: project-skill-architect
description: Scaffold and maintain repository-scoped engineering skills (Tier 1-2 layouts, domain Hard Stop Gates, CLI verification contracts, Dual-Cockpit buses, and lessons-learned archives) for active software codebases. Use ONLY when setting up, auditing, or pruning (/no-prose) a dedicated skill for a software, game, web, or CLI repository with runnable build/verify commands. Do NOT use for saving brainstorming ideas as skills, general-purpose personal skills, or non-codebase task automation.
license: MIT
metadata:
  version: "2.3.0"
---

# Project Skill Architect

Meta-skill for architecting and maintaining compact, high-signal project skills across software, game, web, CLI, and data repositories. Focuses project skills strictly on **domain invariants, real risk gates, and runnable verification commands** while encoding enforceable rules in code rather than prose.

## HARD STOP GATE

1. **Clarify Before Scaffolding:** Never generate or overwrite a project skill with silent assumptions. Gather missing intake facts (stack, true risk boundaries, verification mode, scale) and state defaults upfront.
2. **Tier Proportionality (`Tier 1` vs `Tier 2`):** Use single-file `Tier 1` (`SKILL.md` only) for focused repos and modular `Tier 2` (`SKILL.md` + `references/`) for multi-phase apps. Never inject `.skill-dev.json` edit locks or custom JSON blackboxes.
3. **Slim Boot & `/no-prose` Discipline:** Keep `SKILL.md <= 10KB` (`< 500` lines) and every `references/*.md <= 15KB` (1-level deep). Omit generic coding truisms, encode enforceable rules into schemas or CLI gates first, and prune prose once enforced by code.
4. **Token-Efficient English + Verbatim Domain Terms:** Write `SKILL.md` and `references/*.md` in concise English by default for token efficiency, while preserving domain-critical proper nouns, prompt literals, or target-language contracts verbatim. Keep user chat in the user's language.
5. **Zero Personal Paths & Audited Completion:** Use only repo-relative paths, env vars, or config files (zero personal paths or secrets), and pass Step 4's Verification Audit before finishing.

## Quick Commands (Show in user's language when invoked with no task or "help")

- **Scaffold Skill:** Run `python scripts/init_skill.py --name <skill-name> --tier <1|2> --out <skills-dir>`, then fill in repo invariants and verify commands.
- **Audit & `/no-prose` Prune:** Run `python scripts/audit_skill.py <skill-dir>`, promote enforceable rules to CLI checks, and delete dead prose.
- **Add Rule / `/correct`:** Encode a recurring mistake at the highest deterministic layer (schema -> contract CLI -> test -> doc last).
- **Split to Tier 2:** Refactor a growing `SKILL.md` (`> 8KB` or `350` lines) into `references/` playbooks.

## On-Demand Routing Table

Load **ONLY** the reference file needed for the current task:

| Situation / Phase | What It Covers | Load ONLY This File |
| :--- | :--- | :--- |
| **Scaffolding a Project Skill** | `Tier 1` / `Tier 2` directory layouts, `SKILL.md` skeletons, optional `staging -> output` add-on | `references/tier-templates.md` |
| **Gates, Testing & Maintenance** | Hard Stop Gates, Speed Mode vs test suites, `/no-prose` structural encoding, Dual-Cockpit handoff | `references/qa-and-maintenance.md` |

## Steps

### Step 1: Minimal Intake Protocol (Plan)

Confirm these 4 items (infer from the repository first; ask only what is ambiguous):

1. **Identity & Stack:** Domain (web, API, game, CLI, ML/data), language/framework, and directory layout.
2. **True Risk & Cost Boundaries:** Paid APIs, destructive DB/file mutations, hardware/VRAM limits, golden fixtures, or production deploys requiring pre-approval.
3. **Verification Mode & Commands:** Exact contract/drift CLI (`<2s` Speed Mode with explicit-only test suites, or standard typecheck + unit/integration test suite) defining "done", plus any Dual-Cockpit (`Gemini App` verifier / `Antigravity` executor) bus paths.
4. **Scale (`Tier 1` vs `Tier 2`):** Single-module repo (`Tier 1`) vs multi-phase or full-stack codebase (`Tier 2`).

### Step 2: Select the Appropriate Tier

| Tier | Best For | Layout | Core Safeguards |
| :--- | :--- | :--- | :--- |
| **Tier 1 (Single-File)** | Utilities, libraries, CLIs, single-module services | `SKILL.md` (`<= 10KB`) | Domain Hard Stop Gate, Quick Commands, domain invariants, runnable Verification Contract |
| **Tier 2 (Modular)** | Full-stack apps, games, multi-phase or Dual-Cockpit repos | `SKILL.md` + `references/playbook-*.md` + `references/lessons-learned.md` (+ optional `dev-todo.md`) | On-demand 1-playbook routing (`<= 15KB` each), path-matched verify, failure archive, thread handoff |

- **Promotion Trigger:** Upgrade `Tier 1 -> Tier 2` only when `SKILL.md` exceeds **8KB (or 350 lines)**.

### Step 3: Draft Using the Compact Project Skill Contract (Implement)

Run `python scripts/init_skill.py --name <skill-name> --tier <1|2> --out <skills-dir>` first to stamp a validated skeleton without manual copy-paste, then populate these 5 blocks:

1. **HARD STOP GATE:** Restrict strictly to high-impact hazards (paid APIs, destructive ops, hardware/VRAM safety, determinism/golden schemas, 2-strike premise stop, no auto-push). Never promote temporary tool workarounds into permanent gates.
2. **Quick Commands:** Concise 3-5 bullet menu. Offer to log an entry in `lessons-learned.md` only after resolving a non-obvious, high-recurrence root cause that cannot yet be enforced in code.
3. **Core Architecture & Domain Invariants (+ Routing Table in Tier 2):** Repo layout, non-obvious domain math/state contracts, Dual-Cockpit file ownership (when applicable), and a routing table mapping each subsystem to one `references/playbook-*.md`.
4. **Verification Policy & Structural Encoding (`/correct` & `/no-prose`):**
   - **Match Repo Speed Policy:** Support either `Speed Mode` (`<2s` deterministic contract/drift CLI on every edit; heavy `pytest`/`vitest` suites explicit-only) or `Standard Mode` (focused regression tests on behavior changes).
   - **Encode Lessons in Structure:** Enforce invariants via types/schemas (`StrictInt`) and fast contract CLIs first; delete prose warnings once code enforces them.
   - **Full-Stack Sync & Clean Cutover:** Update coupled schemas, prompts, grammars, scripts, UI, and checks together. Delete dead shims once callers migrate unless protecting golden fixtures or saved data.
5. **Verification Contract & Git Hygiene:** Path-matched deterministic CLI commands (`exit code 0`), anti-proxy metric checks (`explain-the-number`), verbose logs routed to gitignored `logs/` or `--blind` bundles, and repo-relative paths only.

### Step 4: Verification Audit (Verify)

Run the bundled deterministic validator first (`python scripts/audit_skill.py <skill-dir>` -> exit code `0`), then confirm all 4 checks pass before reporting completion:

1. **Size & Structure (automated):** Valid YAML frontmatter (`name == folder`, `description`), `SKILL.md <= 10KB` (`< 500` lines), `HARD STOP GATE` in first 60 lines, `references/*.md <= 15KB` (1-level deep), and zero broken relative links.
2. **Portability (automated):** `0` personal absolute paths, `0` hardcoded secrets, `0` machine-locked assumptions.
3. **Anti-Ceremony & `/no-prose` Proportionality:** Respects the repo's explicit testing mode, zero `.skill-dev.json` edit locks, and zero generic coding essays or prose duplicating deterministic CLI checks.
4. **Verifiability:** Every key invariant maps to a concrete, runnable CLI check or measurable pass criterion.
