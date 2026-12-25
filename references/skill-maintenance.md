# Skill Maintenance & Evolution Rules

Use this reference when maintaining, upgrading, or debugging an existing project skill over time.

## 1. Failure Archive (`references/lessons-learned.md`)

Whenever a recurring bug, rejected approach, or deceptive QA false-positive happens, record it concisely so future sessions do not repeat the mistake.

**Entry Format:**

```markdown
### [YYYY-MM-DD] Short Title of Failure / Regression
- **Symptom:** What went wrong.
- **Root Cause:** Why it actually happened.
- **Rule / Fix Added:** Exact script fix, test case, or gate added to prevent recurrence.
```

## 2. Edit Lock & 2-Stage Dev Boot (`.skill-dev.json`)

To prevent accidental edits to core engine logic during normal project execution and keep production boot slim:

- Keep `.skill-dev.json` in the project root with `{"allow_skill_edit": false, "dev_skills": []}` during normal work.
- Only modify `SKILL.md`, `scripts/`, `references/`, or `assets/` when `"allow_skill_edit": true` is explicitly enabled.
- **Stage-2 Dev Skill Registry (`dev_skills`):** In dev mode (`allow_skill_edit: true`), load optional developer-only skills from `.skill-dev.json` without editing `SKILL.md`:
  - Entry fields: `name` (installed skill name) or repo-relative `path`, `when` (`"always"` or task tag like `"sdk"`, `"ui"`, `"rd"`), and `enabled` (`true`/`false`).
  - When locked (`allow_skill_edit: false`), return `[]` and skip all Stage-2 dev docs/skills.
- After modifying engine scripts, run the full engine test suite (e.g., `pytest`) before switching back to production mode.

## 3. Cross-Thread Boot TODO Queue & Do-Not-Regress Guardrails

For multi-session Tier 2/3 repositories, maintain `references/skill-dev-todo.md` (booted on Turn 1 when in dev mode):

1. **Do-Not-Regress Guardrails (Top Section):** Summarize empirically validated architectural decisions and rejected approaches (linking to `lessons-learned.md`) so fresh threads never re-attempt failed designs.
2. **Priority Queue (`P0 -> P1 -> P2`):** Inspect open `[ ]` items on Turn 1, confirm scope before editing, and obey the Test Code Pre-Approval Gate.
3. **In-Place Tracking & Tag Pruning:** Flip `[ ]` to `[x]` with the verifying test/command name in the **same change**. Prune completed `[x]` blocks when cutting a release tag (`skill-vX.Y`).

## 4. Full-Stack Contract Sync & Zero Legacy Shims

Prevent silent drift between specs, code, UI, and tests:

- **Full-Stack Sync Gate:** Whenever a contract, schema, slot count, CLI flag, or default value changes, `grep` the repository and update all coupled prompts, scripts, UI copy, config files, and tests in the same change.
- **Zero Legacy Shims:** Delete retired shims, compatibility fallbacks, and deprecated aliases immediately and update all callers rather than carrying dead branches forward.

## 5. Proactive Thread Rotation (Context Compaction Defense)

Long sessions degrade instruction adherence. Propose rotating to a fresh thread ONLY when real context pressure occurs:

- Context compaction has triggered.
- 4 or more heavy code/visual iteration rounds have accumulated.
- The project is pivoting to a new major phase (e.g., Architecture -> Implementation -> Release).

**Rotation Handoff Checklist:**

1. Update workspace/project state file (e.g., `workspace.json` or `skill-dev-todo.md`).
2. Ensure all verified changes are cleanly saved (and provide a commit command if ready).
3. State the exact trigger for rotating and provide a 3-line starter prompt (HEAD/branch, active workspace, done, next) for the new thread.

## 6. Portability, Language & Size Hygiene

Before tagging or releasing a skill update:

- **Auto-English Authoring:** Keep all skill files (`SKILL.md` and `references/*.md`) in concise English automatically, even if the user gives feedback in Korean or another language. Users do not manually edit skill files, and English maximizes token efficiency under compaction limits. (If a non-English skill is ever explicitly forced, cap `SKILL.md` at `<= 7-8KB` or 300 lines.)
- **Size Ceilings:** Confirm `SKILL.md` remains `<= 10KB` (under 500 lines) and every individual `references/*.md` file remains `<= 15KB` (split by phase or feature if exceeded to prevent the balloon effect).
- **Tier 1 -> Tier 2 Promotion Trigger:** When a Tier 1 `SKILL.md` exceeds `8KB` (or 350 lines), split detailed workflows into `references/` and upgrade to Tier 2.
- **Zero Personal Paths:** Search for accidental personal paths (`/Users/...`, `C:\Users\...`), hardcoded API keys, or machine-specific binary paths.
- **Automated Invariant Gate (Tier 3):** Run `test_skill_invariants.py` (verifying byte ceilings, `name == folder`, `< 500` lines, and `0` personal paths) before tagging `skill-vX.Y`.
- **Rule Pruning:** Ensure every new rule in `SKILL.md` has a clear verification mechanism; delete redundant prose.

## 7. Downstream Template Sync (`Sync Template` Protocol)

When `project-skill-architect` releases a new version, upgrade existing downstream project skills without overwriting project-specific content:

1. **Read Versions:** Inspect the downstream skill's `metadata.template_version` (default `"0.0.0"` if absent) and compare it against `project-skill-architect`'s `metadata.version` and `CHANGELOG.md`.
2. **No-Op Short-Circuit:** If versions already match, report that the skill is up to date and exit cleanly.
3. **Compute Minimal Delta:** Read only the `CHANGELOG.md` entries newer than `template_version`.
4. **Safe Merge:** Apply only new structural/policy blocks (e.g., new QA gates, Quick Commands, layout rules) using minimal diffs. NEVER overwrite project-specific stack details, CLI verify commands, `lessons-learned.md`, or `dev-todo.md`.
5. **Bump & Audit:** Update `metadata.template_version` to the latest template version and run the 4-point Verification Audit before reporting completion.

## 8. Internal Git Version Control

Manage skill evolution internally with Git (keeping the repository clean, reversible, and shareable):

1. **Repo Hygiene Files:** For standalone skills, include `.gitignore` (excluding `.env`, `.skill-dev.json`, OS/editor temp files, `temp/`, `__pycache__/`) and `.gitattributes` (enforcing LF line endings for `.md`, `.json`, `.yml`, `.yaml`, `.py`, `.sh`).
2. **SemVer, Tags & Changelog:** Keep `SKILL.md` `metadata.version` synchronized with Git release tags (`vX.Y.Z`, or `skill-vX.Y` for embedded Tier 3 engine skills) and record notable changes in `CHANGELOG.md` so downstream skills can run `Sync Template`.
3. **Diff Review Before Release:** Inspect `git status` and `git diff` (and pass the Verification Audit / invariant tests) before committing or tagging.
4. **No Auto-Commit / No Auto-Push:** Never run `git commit`, `git tag`, or `git push` autonomously unless explicitly requested. Always present copy-pasteable commands for user approval.
5. **Safe History:** Prefer additive commits or `git revert` over `git push --force` or history rewrites on shared remotes.
