#!/usr/bin/env python3
"""Deterministic CLI validator (lightweight harness) for Agent Skills.

Checks:
  1. SKILL.md presence, UTF-8 validity, and YAML frontmatter (name, description).
  2. Size & line budgets (SKILL.md <= 10KB & < 500 lines; references/*.md <= 15KB, 1-level deep).
  3. HARD STOP GATE placement near the top of SKILL.md (first 60 lines).
  4. Portability & secret hygiene (no personal absolute paths or common API token prefixes).
  5. Broken local relative links and SKILL.md backticked references/scripts paths.

Exit code: 0 on PASS, 1 on FAIL. Zero external dependencies (Python 3 stdlib only).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SKILL_MAX_BYTES = 10_240
SKILL_MAX_LINES = 500
REF_MAX_BYTES = 15_360
GATE_MAX_LINE = 60
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

PERSONAL_PATH_RES = [
    re.compile(r"[A-Za-z]:\\Users\\(?![<$%])[^\s\\/:*?\"<>|]+"),
    re.compile(r"/Users/(?![<$%])[^\s/]+/"),
    re.compile(r"/home/(?![<$%])[^\s/]+/"),
]

SECRET_RES = [
    re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
    re.compile(r"\bghp_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bAIza[0-9A-Za-z_-]{20,}\b"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
]

MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#\s]+)(?:#[^)]*)?\)")
BACKTICK_PATH_RE = re.compile(r"`((?:references|scripts)/[a-z0-9][a-z0-9._-]*\.(?:md|py|sh|json))`")


def strip_fenced_blocks(text: str) -> str:
    """Remove fenced ``` code blocks while preserving line structure."""
    out: list[str] = []
    in_fence = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            out.append("")
            continue
        out.append("" if in_fence else line)
    return "\n".join(out)


def parse_frontmatter(text: str) -> tuple[dict[str, str], str] | tuple[None, str]:
    """Parse minimal top-level YAML frontmatter keys (name, description)."""
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return None, "Missing opening '---' YAML frontmatter delimiter."
    lines = text.splitlines()
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, "Missing closing '---' YAML frontmatter delimiter."

    fields: dict[str, str] = {}
    for line in lines[1:end_idx]:
        if not line.strip() or line.lstrip().startswith("#") or line.startswith((" ", "\t")):
            continue
        if ":" not in line:
            continue
        key, val = line.split(":", 1)
        fields[key.strip()] = val.strip().strip('"').strip("'")
    body = "\n".join(lines[end_idx + 1 :])
    return fields, body


def scan_hygiene(rel_path: str, content: str, errors: list[str]) -> None:
    for rx in PERSONAL_PATH_RES:
        if rx.search(content):
            errors.append(f"[portability] Personal absolute path found in {rel_path}")
            break
    for rx in SECRET_RES:
        if rx.search(content):
            errors.append(f"[security] Potential hardcoded secret found in {rel_path}")
            break


def audit_skill(skill_dir: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    info: list[str] = []

    if not skill_dir.is_dir():
        return [f"[path] Directory not found: {skill_dir}"], info

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"[structure] Missing SKILL.md in {skill_dir}"], info

    raw_bytes = skill_md.read_bytes()
    try:
        text = raw_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        return [f"[encoding] SKILL.md is not valid UTF-8: {exc}"], info

    lines = text.splitlines()
    info.append(f"SKILL.md: {len(raw_bytes)} B / {len(lines)} lines")
    if len(raw_bytes) > SKILL_MAX_BYTES:
        errors.append(f"[size] SKILL.md exceeds {SKILL_MAX_BYTES} B ({len(raw_bytes)} B)")
    if len(lines) >= SKILL_MAX_LINES:
        errors.append(f"[size] SKILL.md must be < {SKILL_MAX_LINES} lines ({len(lines)} lines)")

    fields, body = parse_frontmatter(text)
    if fields is None:
        errors.append(f"[frontmatter] {body}")
    else:
        name = fields.get("name", "")
        desc = fields.get("description", "")
        if not name:
            errors.append("[frontmatter] Missing required field 'name'")
        elif len(name) > 64 or not NAME_RE.match(name):
            errors.append(f"[frontmatter] Invalid 'name' format: {name!r}")
        elif name != skill_dir.name:
            errors.append(
                f"[frontmatter] 'name' ({name!r}) does not match folder name ({skill_dir.name!r})"
            )
        if not desc:
            errors.append("[frontmatter] Missing required field 'description'")
        elif len(desc) > 1024:
            errors.append(f"[frontmatter] 'description' exceeds 1024 chars ({len(desc)})")

    head_slice = "\n".join(lines[:GATE_MAX_LINE])
    if "HARD STOP GATE" not in head_slice:
        errors.append(f"[structure] 'HARD STOP GATE' not found within first {GATE_MAX_LINE} lines")

    scan_hygiene("SKILL.md", text, errors)
    clean_skill = strip_fenced_blocks(text)

    repo_root: Path | None = None
    for parent in list(skill_dir.parents)[:3]:
        if (parent / ".git").exists():
            repo_root = parent
            break

    def target_exists(rel_target: str) -> bool:
        if (skill_dir / rel_target).exists():
            return True
        if repo_root is not None and (repo_root / rel_target).exists():
            return True
        return False

    for match in MD_LINK_RE.finditer(clean_skill):
        target = match.group(1)
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        if not target_exists(target):
            errors.append(f"[link] Broken relative link in SKILL.md: {target}")

    # Check backticked paths inside On-Demand Routing Table + any scripts/*.py|sh references
    routing_section = []
    in_routing = False
    for line in clean_skill.splitlines():
        if line.startswith("## ") and "Routing" in line:
            in_routing = True
            continue
        if in_routing and line.startswith("## "):
            in_routing = False
        if in_routing:
            routing_section.append(line)
    for match in BACKTICK_PATH_RE.finditer("\n".join(routing_section)):
        target = match.group(1)
        if not target_exists(target):
            errors.append(f"[link] Routing target missing from SKILL.md: {target}")
    for match in BACKTICK_PATH_RE.finditer(clean_skill):
        target = match.group(1)
        if target.startswith("scripts/") and not target_exists(target):
            errors.append(f"[link] Referenced script missing from SKILL.md: {target}")

    refs_dir = skill_dir / "references"
    if refs_dir.is_dir():
        for item in sorted(refs_dir.iterdir()):
            if item.is_dir():
                errors.append(
                    f"[structure] Nested directory inside references/ (keep 1-level deep): references/{item.name}/"
                )
                continue
            if item.suffix.lower() != ".md":
                continue
            r_bytes = item.read_bytes()
            rel = f"references/{item.name}"
            info.append(f"{rel}: {len(r_bytes)} B")
            if len(r_bytes) > REF_MAX_BYTES:
                errors.append(f"[size] {rel} exceeds {REF_MAX_BYTES} B ({len(r_bytes)} B)")
            try:
                r_text = r_bytes.decode("utf-8")
            except UnicodeDecodeError as exc:
                errors.append(f"[encoding] {rel} is not valid UTF-8: {exc}")
                continue
            scan_hygiene(rel, r_text, errors)
            clean_ref = strip_fenced_blocks(r_text)
            for match in MD_LINK_RE.finditer(clean_ref):
                target = match.group(1)
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                if not (item.parent / target).exists() and not (skill_dir / target).exists():
                    errors.append(f"[link] Broken relative link in {rel}: {target}")

    return errors, info


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate an Agent Skill directory.")
    parser.add_argument(
        "skill_dir",
        nargs="?",
        default=".",
        help="Path to the skill root directory containing SKILL.md (default: .)",
    )
    args = parser.parse_args()
    target = Path(args.skill_dir).resolve()

    errors, info = audit_skill(target)
    print(f"Audit target: {target.name}")
    for line in info:
        print(f"  - {line}")
    if errors:
        print(f"FAIL ({len(errors)} issue(s)):")
        for err in errors:
            print(f"  x {err}")
        return 1
    print("PASS: All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
