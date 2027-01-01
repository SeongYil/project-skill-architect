#!/usr/bin/env python3
"""Deterministic scaffolder for new Tier 1 or Tier 2 Agent Skills.

Usage:
  python scripts/init_skill.py --name my-app --tier 1 --out .agents/skills
  python scripts/init_skill.py --name my-game --tier 2 --out .agents/skills --description "..."

Creates the directory layout with valid YAML frontmatter, HARD STOP GATE,
Quick Commands, and Verification Contract skeletons, then immediately runs
audit_skill.py on the generated skill directory.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from audit_skill import NAME_RE, audit_skill  # noqa: E402


def title_from_slug(slug: str) -> str:
    return " ".join(part.capitalize() for part in slug.split("-"))


def build_tier1_skill(name: str, title: str, description: str) -> str:
    return f"""---
name: {name}
description: {description}
metadata:
  version: "1.0.0"
---

# {title} Skill

## HARD STOP GATE

1. **Risk & Cost Guard:** Never invoke paid external APIs, destructive DB/file commands, or production deploys without explicit user approval.
2. **Domain Invariant Guard:** Replace with the 1-2 non-negotiable invariants unique to this repository.
3. **Local Verify & No Auto-Push:** Run path-matched verification commands before reporting completion, and never auto-push.

## Quick Commands (Show in user's language when invoked with no task or "help")

- **Verify:** Run the repo verification command and report pass/fail status.
- **Add Rule:** Encode a recurring mistake at the highest deterministic layer (schema -> CLI -> test -> doc last).
- **Handoff:** Summarize state, provide a copy-pasteable commit command, and write a next-thread starter prompt.

## Core Architecture & Domain Invariants

- **Layout:** `<key relative directories and entrypoints>`
- **Invariants:** `<2-4 high-signal rules unique to this codebase>`

## Verification Contract

- **Typecheck / Lint:** `<cmd>`
- **Automated Tests / Drift CLI:** `<cmd>`
- **Build / Smoke Check:** `<cmd>`
"""


def build_tier2_skill(name: str, title: str, description: str) -> str:
    return f"""---
name: {name}
description: {description}
metadata:
  version: "1.0.0"
---

# {title} Skill

## HARD STOP GATE

1. **Risk & Cost Guard:** Never invoke paid external APIs, destructive DB/file commands, or production deploys without explicit user approval.
2. **Domain Invariant Guard:** Replace with the 1-2 non-negotiable invariants unique to this repository.
3. **Local Verify & No Auto-Push:** Run path-matched verification commands before reporting completion, and never auto-push.

## Quick Commands (Show in user's language when invoked with no task or "help")

- **Verify:** Run the path-matched verification commands and report pass/fail status.
- **Add Rule:** Encode a recurring mistake at the highest deterministic layer (schema -> CLI -> test -> doc last).
- **Log Lesson:** Record a non-obvious root cause in `references/lessons-learned.md`.
- **Handoff:** Summarize state, provide a copy-pasteable commit command, and write a next-thread starter prompt.

## On-Demand Routing Table

Load **ONLY** the reference file needed for the current task:

| Situation / Subsystem | What It Covers | Load ONLY This File |
| :--- | :--- | :--- |
| **Core Architecture & Conventions** | Key modules, domain contracts, build/deploy workflow | `references/playbook-core.md` |
| **Known Regressions** | Non-obvious root causes not yet enforced in code | `references/lessons-learned.md` |

## Core Architecture & Domain Invariants

- **Layout:** `<key relative directories and entrypoints>`
- **Invariants:** `<2-4 high-signal rules unique to this codebase>`

## Verification Contract

- **Typecheck / Lint:** `<cmd>`
- **Automated Tests / Drift CLI:** `<cmd>`
- **Build / Smoke Check:** `<cmd>`
"""


def build_playbook_core(title: str) -> str:
    return f"""# {title} Core Playbook

Fill this file with repo-specific architecture details, domain formulas, edge cases,
and operational procedures that would bloat `SKILL.md`. Keep it `<= 15KB`.

## 1. Key Modules & Data Flow

- `<module>`: `<responsibility>`

## 2. Domain Contracts & Edge Cases

- `<invariant or edge case>`

## 3. Operational Procedures

- `<deploy, migration, or release steps>`
"""


def build_lessons_learned(title: str) -> str:
    return f"""# {title} Lessons Learned

Archive only non-obvious, high-recurrence root causes that cannot yet be enforced
by types, schemas, or fast CLI checks. Delete entries once promoted to code gates.

## Entry Format

```markdown
### [YYYY-MM-DD] Short Title
- **Symptom:** What went wrong.
- **Root Cause:** Why it actually happened.
- **Rule / Fix Added:** Exact code/gate fix added to prevent recurrence.
```
"""


def scaffold_skill(
    name: str,
    tier: int,
    out_dir: Path,
    description: str | None = None,
    force: bool = False,
) -> Path:
    if len(name) > 64 or not NAME_RE.match(name):
        raise ValueError(
            f"Invalid skill name {name!r}. Use 1-64 lowercase letters, digits, and single hyphens."
        )
    if tier not in (1, 2):
        raise ValueError(f"Unsupported tier {tier!r}. Choose 1 or 2.")

    target = (out_dir / name).resolve()
    if target.exists() and not force:
        raise FileExistsError(f"Target already exists: {target} (pass --force to overwrite)")

    title = title_from_slug(name)
    desc = (description or "").strip() or (
        f"Project-specific engineering skill for {title}. "
        f"Use when implementing, testing, or maintaining the {name} repository."
    )
    if len(desc) > 1024:
        raise ValueError(f"Description exceeds 1024 chars ({len(desc)}).")

    target.mkdir(parents=True, exist_ok=True)
    if tier == 1:
        (target / "SKILL.md").write_text(
            build_tier1_skill(name, title, desc), encoding="utf-8", newline="\n"
        )
    else:
        refs = target / "references"
        refs.mkdir(parents=True, exist_ok=True)
        (target / "SKILL.md").write_text(
            build_tier2_skill(name, title, desc), encoding="utf-8", newline="\n"
        )
        (refs / "playbook-core.md").write_text(
            build_playbook_core(title), encoding="utf-8", newline="\n"
        )
        (refs / "lessons-learned.md").write_text(
            build_lessons_learned(title), encoding="utf-8", newline="\n"
        )
    return target


def main() -> int:
    parser = argparse.ArgumentParser(description="Scaffold a new Tier 1 or Tier 2 Agent Skill.")
    parser.add_argument("--name", required=True, help="Lowercase kebab-case skill name (matches folder).")
    parser.add_argument("--tier", type=int, choices=(1, 2), default=1, help="Skill tier (1 or 2).")
    parser.add_argument(
        "--out",
        default=".agents/skills",
        help="Parent directory where <name>/ will be created (default: .agents/skills).",
    )
    parser.add_argument("--description", default=None, help="Optional YAML frontmatter description.")
    parser.add_argument("--force", action="store_true", help="Overwrite existing files if folder exists.")
    args = parser.parse_args()

    try:
        target = scaffold_skill(
            name=args.name.strip(),
            tier=args.tier,
            out_dir=Path(args.out),
            description=args.description,
            force=args.force,
        )
    except (ValueError, FileExistsError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(f"Scaffolded Tier {args.tier} skill: {target}")
    errors, info = audit_skill(target)
    for line in info:
        print(f"  - {line}")
    if errors:
        print(f"FAIL ({len(errors)} issue(s)):")
        for err in errors:
            print(f"  x {err}")
        return 1
    print("PASS: Generated skill passed audit_skill.py.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
