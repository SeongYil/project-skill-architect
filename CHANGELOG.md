# Changelog

All notable template and contract changes to `project-skill-architect` are documented here so downstream project skills can safely migrate via `Sync Template` (`metadata.template_version`).

## [1.1.0] - 2026-12-25

### Added
- **Internal Git Version Control:** Documented standard Git-based versioning across `SKILL.md`, `references/skill-maintenance.md` (§8), and `references/tier-templates.md`: `.gitignore`/`.gitattributes` (LF hygiene), `metadata.version` synced with `vX.Y.Z` tags and `CHANGELOG.md`, `git status`/`git diff` review pre-release, no auto-commit/push, and safe rollback rules.

## [1.0.0] - 2026-12-25

### Baseline Template Contract
- **Standard 1-Level Layout:** `SKILL.md` (`<= 10KB`, `< 500` lines) + 1-level-deep `scripts/`, `references/` (`<= 15KB` each), `assets/`, plus optional `works/` for Tier 3.
- **Discoverability:** Built-in `Quick Commands` onboarding block (shown on no-task/`help` invocation) + 1-line Contextual Action Hints (`Add Rule` / `Log Lesson`).
- **QA & Safety Gates:** Domain Hard Stop Gates, Test Code Pre-Approval & Anti-Bloat Gate, Path-Aware Verify & No Auto-Commit, Deterministic CLI First, and 3-Layer Live SDK SSOT Gate.
- **Tier 2-3 Evolution:** `.skill-dev.json` 2-stage boot & `dev_skills` registry, cross-thread `skill-dev-todo.md` (`P0->P2` + `Do-Not-Regress` guardrails), Full-Stack Contract Sync & Zero Legacy Shims, Diagnostic Activity Blackbox (`recent_activity.json` / `failure_context.json`), and automated `test_skill_invariants.py` gate.
- **Downstream Versioning:** Stamp `metadata.template: "project-skill-architect"` and `metadata.template_version: "1.0.0"` in every scaffolded skill's `SKILL.md` frontmatter.
