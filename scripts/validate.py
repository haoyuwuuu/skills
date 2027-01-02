#!/usr/bin/env python3
"""Check the skills in this repo against the rules in AGENTS.md.

The rules come from Anthropic's "The Complete Guide to Building Skills for
Claude" and the Agent Skills standard (https://agentskills.io/specification),
narrowed to what loads everywhere this repo is used: Claude Code, the Claude
app and API, Codex and Gemini CLI.

    python3 scripts/validate.py                    # every skill + marketplace.json
    python3 scripts/validate.py skills/skill-name  # only these skill folders

A file that several skills use is kept once in common/. A skill names it by
its path in this repo (common/references/get-text.md), and its SKILL.md says
once where that is from the skill folder (../../common/...). A skill that
holds its own copy, or names a common file that doesn't exist, is an error.

Exits 1 if any check fails with an error; warnings alone exit 0.
Standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO / "skills"
COMMON_DIR = REPO / "common"
MARKETPLACE = REPO / ".claude-plugin" / "marketplace.json"

# The Claude app and API reject any other frontmatter key.
ALLOWED_KEYS = ("name", "description", "license", "compatibility", "metadata", "allowed-tools")
NAME_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
RESERVED_WORDS = ("claude", "anthropic")
MAX_NAME = 64
MAX_DESCRIPTION = 1024
MAX_COMPATIBILITY = 500
MAX_LINES = 500  # agentskills.io: keep SKILL.md under 500 lines
MAX_WORDS = 5000  # the guide: "Keep SKILL.md under 5,000 words"

KEY_LINE_RE = re.compile(r"([A-Za-z][A-Za-z0-9_-]*):(.*)")
YAML_SPECIAL_START = set("-?:,[]{}#&*!|>'\"%@`")
# Unquoted values YAML would read as something other than text.
NON_STRING_RE = re.compile(
    r"true|false|yes|no|on|off|null|~"
    r"|[-+]?(?:\d[\d_]*(?:\.[\d_]*)?|\.\d[\d_]*)(?:e[-+]?\d+)?"
    r"|0x[0-9a-f]+|0o[0-7]+|[-+]?\.(?:inf|nan)"
    r"|\d{4}-\d\d?-\d\d?(?:[t ].*)?",
    re.IGNORECASE,
)
LINK_RE = re.compile(r"\[[^\]]*\]\(\s*([^)\s]+)[^)]*\)")
CODE_PATH_RE = re.compile(r"`((?:references|scripts|assets)/[^`\s]+)`")
COMMON_PATH_RE = re.compile(r"`((?:\.\./\.\./)?common/[^`\s]+)`")
FENCE_RE = re.compile(r"^(```|~~~).*?^\1[ \t]*$", re.MULTILINE | re.DOTALL)


class FrontmatterError(Exception):
    """The frontmatter can't be read the same way by every tool."""


def split_frontmatter(text: str) -> tuple[list[str], str]:
    """Return the frontmatter lines (without the --- fences) and the body."""
    if text.startswith("﻿"):
        raise FrontmatterError("remove the byte-order mark at the start of SKILL.md")
    lines = text.splitlines()
    if not lines or lines[0].rstrip() != "---":
        raise FrontmatterError("SKILL.md must start with a '---' line that opens the YAML frontmatter")
    for i in range(1, len(lines)):
        if lines[i].rstrip() == "---":
            return lines[1:i], "\n".join(lines[i + 1 :])
    raise FrontmatterError("the frontmatter has no closing '---' line")


def parse_scalar(text: str, where: str) -> str:
    """Read one single-line YAML value, refusing anything a strict parser could misread."""
    quote_hint = "wrap the value in double quotes"
    if text.startswith('"'):
        try:
            value = json.loads(text)  # JSON strings are a subset of YAML double-quoted strings
        except ValueError:
            raise FrontmatterError(
                f'{where}: can\'t read this double-quoted value; close the quotes and write an inner " as \\"'
            ) from None
        return value
    if text.startswith("'"):
        inner = text[1:-1]
        if len(text) < 2 or not text.endswith("'") or "'" in inner.replace("''", ""):
            raise FrontmatterError(
                f"{where}: can't read this single-quoted value; close the quotes and write an inner ' as ''"
            )
        return inner.replace("''", "'")
    if text[0] in "|>":
        raise FrontmatterError(f"{where}: put the value on one line; block values (| or >) aren't supported here")
    if text[0] in YAML_SPECIAL_START:
        raise FrontmatterError(f"{where}: a value starting with '{text[0]}' means something else in YAML; {quote_hint}")
    if ": " in text or ":\t" in text or text.endswith(":"):
        raise FrontmatterError(f"{where}: an unquoted ': ' makes strict YAML parsers fail; {quote_hint}")
    if " #" in text or "\t#" in text:
        raise FrontmatterError(f"{where}: ' #' starts a YAML comment and would cut the value short; {quote_hint}")
    if NON_STRING_RE.fullmatch(text):
        raise FrontmatterError(f"{where}: YAML reads {text!r} as a number, date, boolean or null; {quote_hint}")
    return text


def parse_frontmatter(lines: list[str]) -> dict:
    """Parse the small YAML subset skills need: one-line values, plus one nested level (metadata)."""
    data: dict = {}
    parent = None  # top-level key whose indented children are being read
    child_indent = None
    for number, raw in enumerate(lines, start=2):
        where = f"SKILL.md line {number}"
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = raw[: len(raw) - len(raw.lstrip())]
        if "\t" in indent:
            raise FrontmatterError(f"{where}: indent with spaces, not tabs")
        match = KEY_LINE_RE.fullmatch(stripped)
        if not match:
            if stripped.startswith("-"):
                raise FrontmatterError(f"{where}: lists aren't supported; write the value on one line")
            if indent:
                raise FrontmatterError(
                    f"{where}: unexpected indented line (a value continued from the line above?); "
                    "keep each value on a single line"
                )
            raise FrontmatterError(f"{where}: expected 'key: value'; keep each value on a single line")
        key, rest = match.groups()
        if rest and rest[0] not in " \t":
            raise FrontmatterError(f"{where}: put a space after '{key}:'")
        value = rest.strip()
        if indent:
            if parent is None:
                raise FrontmatterError(f"{where}: unexpected indented line; keep each value on a single line")
            if child_indent is None:
                child_indent = indent
            elif indent != child_indent:
                raise FrontmatterError(f"{where}: indent the keys under '{parent}:' by the same amount")
            target = data[parent]
        else:
            parent, child_indent = None, None
            target = data
        if key in target:
            raise FrontmatterError(f"{where}: '{key}' appears twice")
        if value:
            target[key] = parse_scalar(value, where)
        elif indent:
            raise FrontmatterError(f"{where}: '{key}' has no value; only one level of nesting is supported")
        else:
            target[key] = {}
            parent = key
    return data


def name_problems(value: str, label: str) -> list[str]:
    problems = []
    if not NAME_RE.fullmatch(value) or len(value) > MAX_NAME:
        problems.append(
            f"{label} '{value}' must be kebab-case: lowercase letters, digits and single hyphens, "
            f"at most {MAX_NAME} characters"
        )
    for word in RESERVED_WORDS:
        if word in value.lower():
            problems.append(f"{label} '{value}' contains the reserved word '{word}'")
    return problems


def check_fields(data: dict, folder: str) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    for key in data:
        if key not in ALLOWED_KEYS:
            errors.append(
                f"unknown frontmatter key '{key}'; the Claude app and API accept only {', '.join(ALLOWED_KEYS)}"
            )

    name = data.get("name")
    if not isinstance(name, str) or not name:
        errors.append("the frontmatter needs a one-line 'name'")
    elif name != folder:
        errors.append(f"name '{name}' must match the folder name '{folder}'")
        errors.extend(name_problems(name, "name"))

    description = data.get("description")
    if not isinstance(description, str) or not description.strip():
        errors.append("the frontmatter needs a one-line 'description' saying what the skill does and when to use it")
    else:
        if len(description) > MAX_DESCRIPTION:
            errors.append(f"description is {len(description)} characters; the limit is {MAX_DESCRIPTION}")
        if not re.search(r"\bwhen\b", description, re.IGNORECASE):
            warnings.append("description should say when to use the skill, e.g. 'Use when the user asks to ...'")

    compatibility = data.get("compatibility")
    if compatibility is not None:
        if not isinstance(compatibility, str) or not compatibility.strip():
            errors.append("compatibility must be one line of text")
        elif len(compatibility) > MAX_COMPATIBILITY:
            errors.append(f"compatibility is {len(compatibility)} characters; the limit is {MAX_COMPATIBILITY}")
    for key in ("license", "allowed-tools"):
        if key in data and (not isinstance(data[key], str) or not data[key].strip()):
            errors.append(f"{key} must be one line of text")
    if "metadata" in data and (not isinstance(data["metadata"], dict) or not data["metadata"]):
        errors.append("metadata must be 'key: value' lines indented under 'metadata:'")
    return errors, warnings


def inside(path: Path, root: Path) -> bool:
    return path == root or root in path.parents


def is_placeholder(target: str) -> bool:
    return any(ch in target for ch in "{}<>*$")


def check_links(body: str, skill_dir: Path) -> list[str]:
    """Every relative link and `references/...`-style path must exist, inside the skill folder or in common/."""
    errors = []
    prose = FENCE_RE.sub("", body)
    root = skill_dir.resolve()
    common = COMMON_DIR.resolve()
    for target in LINK_RE.findall(prose) + CODE_PATH_RE.findall(prose):
        if re.match(r"[a-z][a-z0-9+.-]*:", target, re.IGNORECASE) or target.startswith(("#", "/")):
            continue  # a URL, an anchor or an absolute path
        if is_placeholder(target):
            continue
        path = target.split("#", 1)[0]
        resolved = (skill_dir / path).resolve()
        if not inside(resolved, root) and not inside(resolved, common):
            errors.append(f"'{target}' points outside the skill folder, so it won't ship with the skill")
        elif not resolved.exists():
            errors.append(f"SKILL.md refers to '{target}', which doesn't exist")
    return errors


def common_files(root: Path = COMMON_DIR) -> list[Path]:
    """The files kept in common/, as paths from that folder (references/get-text.md)."""
    if not root.is_dir():
        return []
    return sorted(
        p.relative_to(root)
        for p in root.rglob("*")
        if p.is_file() and not any(part.startswith(".") for part in p.relative_to(root).parts)
    )


def check_common(skill_dir: Path) -> list[str]:
    """A skill names a common file by its path in the repo, says once where that is, and holds no copy."""
    errors = []
    names = {rel.as_posix() for rel in common_files()}
    for rel in common_files():
        if (skill_dir / rel).exists() or (skill_dir / rel).is_symlink():
            errors.append(
                f"'{rel}' is also in common/, and a second copy goes out of date; "
                f"remove it from the skill and name the common file, as `common/{rel}`"
            )
    named: set[str] = set()  # common files that some file of the skill names
    located: set[str] = set()  # those that SKILL.md gives as ../../common/...
    for path in sorted(skill_dir.rglob("*.md")):
        try:
            text = FENCE_RE.sub("", path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            continue
        for target in sorted(set(COMMON_PATH_RE.findall(text))):
            if is_placeholder(target):
                continue
            name = target.split("#", 1)[0].removeprefix("../../").removeprefix("common/")
            if name not in names:
                errors.append(f"{path.relative_to(skill_dir)} names '{target}', which is not in common/")
                continue
            named.add(name)
            if target.startswith("../../") and path == skill_dir / "SKILL.md":
                located.add(name)
    for name in sorted(named - located):
        errors.append(
            f"SKILL.md never says where 'common/{name}' is; give its path from the skill folder once, "
            f"as `../../common/{name}`"
        )
    return errors


def check_common_dir() -> list[str]:
    """A common file is read from every skill that names it, so it can name only files in common/."""
    errors = []
    names = {rel.as_posix() for rel in common_files()}
    for rel in common_files():
        try:
            text = FENCE_RE.sub("", (COMMON_DIR / rel).read_text(encoding="utf-8"))
        except UnicodeDecodeError:
            continue  # not text, so it names no files
        for target in sorted(set(CODE_PATH_RE.findall(text))):
            if not is_placeholder(target):
                errors.append(
                    f"{rel} names '{target}', a path inside a skill; each skill has its own files, "
                    f"so a common file can name only files in common/"
                )
        for target in sorted(set(COMMON_PATH_RE.findall(text))):
            name = target.split("#", 1)[0].removeprefix("../../").removeprefix("common/")
            if not is_placeholder(target) and name not in names:
                errors.append(f"{rel} names '{target}', which is not in common/")
    return errors


def check_skill(skill_dir: Path) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) for one skill folder."""
    if not skill_dir.is_dir():
        return [f"{skill_dir} is not a folder"], []
    folder = skill_dir.resolve().name
    errors = name_problems(folder, "folder name")
    warnings: list[str] = []

    entries = {p.name for p in skill_dir.iterdir()}
    if "SKILL.md" not in entries:
        near = sorted(e for e in entries if e.lower() == "skill.md")
        errors.append(f"rename {near[0]} to SKILL.md (exact case)" if near else "missing SKILL.md")
        return errors, warnings
    if any(e.lower() == "readme.md" for e in entries):
        errors.append("remove README.md from the skill folder; put its content in SKILL.md or references/")

    try:
        text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return errors + ["SKILL.md must be UTF-8 text"], warnings
    try:
        fm_lines, body = split_frontmatter(text)
        data = parse_frontmatter(fm_lines)
    except FrontmatterError as exc:
        return errors + [str(exc)], warnings

    if any(ch in line for line in fm_lines for ch in "<>"):
        errors.append("the frontmatter can't contain < or > (it is placed in the system prompt)")
    field_errors, field_warnings = check_fields(data, folder)
    errors += field_errors
    warnings += field_warnings

    if not body.strip():
        errors.append("SKILL.md has no instructions after the frontmatter")
    lines, words = len(text.splitlines()), len(text.split())
    if lines > MAX_LINES:
        warnings.append(f"SKILL.md is {lines} lines; keep it under {MAX_LINES} and move detail to references/")
    if words > MAX_WORDS:
        warnings.append(f"SKILL.md is {words} words; keep it under {MAX_WORDS} and move detail to references/")
    errors += check_links(body, skill_dir)
    errors += check_common(skill_dir)
    return errors, warnings


def check_marketplace(path: Path) -> tuple[list[str], list[str]]:
    """Basic shape of .claude-plugin/marketplace.json (`claude plugin validate .` checks more)."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as exc:
        return [f"not valid JSON: {exc}"], []
    if not isinstance(data, dict):
        return ["must be a JSON object"], []
    errors: list[str] = []
    warnings: list[str] = []
    name = data.get("name")
    if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", name) or ".." in name:
        errors.append("'name' must use letters, digits, '.', '_' or '-' and start with a letter or digit")
    owner = data.get("owner")
    if not isinstance(owner, dict) or not isinstance(owner.get("name"), str) or not owner["name"].strip():
        errors.append("'owner.name' is required")
    plugins = data.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        return errors + ["'plugins' must be a non-empty list"], warnings
    seen = set()
    for i, plugin in enumerate(plugins):
        label = f"plugins[{i}]"
        if not isinstance(plugin, dict) or not isinstance(plugin.get("name"), str):
            errors.append(f"{label} needs a 'name'")
            continue
        if plugin["name"] in seen:
            errors.append(f"{label}: duplicate plugin name '{plugin['name']}'")
        seen.add(plugin["name"])
        source = plugin.get("source")
        if isinstance(source, str):
            if not source.startswith("./"):
                errors.append(f"{label}: a relative 'source' must start with './'")
            elif not (path.parent.parent / source).is_dir():
                errors.append(f"{label}: source '{source}' is not a folder in this repo")
        elif not isinstance(source, dict):
            errors.append(f"{label} needs a 'source'")
        if "version" in plugin:
            warnings.append(
                f"{label}: with a fixed 'version', pushed changes don't reach installed copies until you "
                "bump it; without one, every commit counts as a new version"
            )
    return errors, warnings


def find_skills(root: Path = SKILLS_DIR) -> list[Path]:
    if not root.is_dir():
        return []
    return sorted(p for p in root.iterdir() if p.is_dir() and not p.name.startswith("."))


def resolve_skill(arg: str | Path) -> Path:
    """Accept a skill folder or just a skill's name."""
    path = Path(arg)
    if not path.is_dir() and (SKILLS_DIR / path).is_dir():
        return SKILLS_DIR / path
    return path


def plural(count: int, word: str) -> str:
    return f"{count} {word}{'' if count == 1 else 's'}"


def label_for(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(REPO))
    except ValueError:
        return str(path)


def report(label: str, errors: list[str], warnings: list[str]) -> None:
    status = "FAIL" if errors else "warn" if warnings else "ok"
    print(f"{status:<5} {label}")
    for message in errors:
        print(f"      error: {message}")
    for message in warnings:
        print(f"      warning: {message}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check skills against the rules in AGENTS.md.")
    parser.add_argument("skills", nargs="*", help="skill folders or names to check (default: all of skills/)")
    args = parser.parse_args(argv)

    skill_dirs = [resolve_skill(s) for s in args.skills] or find_skills()
    if not skill_dirs:
        print(f"no skills found in {label_for(SKILLS_DIR)}/")
        return 1
    error_count = warning_count = 0
    for skill_dir in skill_dirs:
        errors, warnings = check_skill(skill_dir)
        report(label_for(skill_dir), errors, warnings)
        error_count += len(errors)
        warning_count += len(warnings)
    if not args.skills and common_files():
        errors = check_common_dir()
        report(label_for(COMMON_DIR), errors, [])
        error_count += len(errors)
    if not args.skills and MARKETPLACE.exists():
        errors, warnings = check_marketplace(MARKETPLACE)
        report(label_for(MARKETPLACE), errors, warnings)
        error_count += len(errors)
        warning_count += len(warnings)

    print(
        f"\n{plural(len(skill_dirs), 'skill')} checked: "
        f"{plural(error_count, 'error')}, {plural(warning_count, 'warning')}."
    )
    return 1 if error_count else 0


if __name__ == "__main__":
    sys.exit(main())
