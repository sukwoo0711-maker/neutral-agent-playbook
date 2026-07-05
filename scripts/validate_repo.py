#!/usr/bin/env python3
"""Local validation for the neutral-agent-playbook repository.

The script intentionally uses only the Python standard library so it can run in
restricted environments. It performs lightweight checks, not a full security
audit.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEXT_SUFFIXES = {".md", ".txt", ".yaml", ".yml", ".json", ".py"}
EXCLUDED_DIRS = {".git", "__pycache__", ".venv", "venv", "build", "dist"}

SECRET_PATTERNS = {
    "generic_secret_assignment": re.compile(
        r"(?i)\b(api[_-]?key|secret|token|password|passwd)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{12,}"
    ),
    "github_token": re.compile(r"gh[pousr]_[A-Za-z0-9_]{20,}"),
    "private_key": re.compile(r"-----BEGIN (RSA |OPENSSH |EC |DSA )?PRIVATE KEY-----"),
    "aws_access_key": re.compile(r"AKIA[0-9A-Z]{16}"),
}

INTERNAL_PATTERNS = {
    "private_ipv4": re.compile(r"\b(10|172\.(1[6-9]|2[0-9]|3[0-1])|192\.168)\.\d{1,3}\.\d{1,3}\b"),
    "internal_hostname": re.compile(r"(?i)\b[a-z0-9-]+\.(corp|internal|intranet|localdomain)\b"),
}


def iter_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if path.is_dir():
            continue
        if any(part in EXCLUDED_DIRS for part in path.parts):
            continue
        files.append(path)
    return files


def check_json(files: list[Path]) -> list[str]:
    errors: list[str] = []
    for path in files:
        if path.suffix.lower() != ".json":
            continue
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001 - report validation details
            errors.append(f"JSON parse failed: {path.relative_to(ROOT)}: {exc}")
    return errors


def parse_rules_yaml() -> list[dict[str, str]]:
    path = ROOT / "docs" / "ai" / "rules.yaml"
    rules: list[dict[str, str]] = []
    current: dict[str, str] | None = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if line.startswith("  - id: "):
            if current:
                rules.append(current)
            current = {"id": line.split(": ", 1)[1].strip('"')}
            continue
        if current is not None and line.startswith("    ") and ": " in line:
            key, value = line.strip().split(": ", 1)
            current[key] = value.strip('"')
    if current:
        rules.append(current)
    return rules


def check_rules_yaml() -> list[str]:
    errors: list[str] = []
    rules = parse_rules_yaml()
    if not rules:
        return ["No rules found in docs/ai/rules.yaml"]
    required = {"id", "level", "scope", "rule", "verify"}
    levels = {"MUST", "MUST_NOT", "SHOULD", "MAY"}
    ids: set[str] = set()
    for idx, rule in enumerate(rules, 1):
        missing = required - set(rule)
        if missing:
            errors.append(f"Rule #{idx} missing keys: {sorted(missing)}")
        rule_id = rule.get("id", "")
        if not re.fullmatch(r"R-[0-9]{3}", rule_id):
            errors.append(f"Invalid rule id: {rule_id}")
        if rule_id in ids:
            errors.append(f"Duplicate rule id: {rule_id}")
        ids.add(rule_id)
        if rule.get("level") not in levels:
            errors.append(f"Invalid rule level for {rule_id}: {rule.get('level')}")
    return errors


def check_practices() -> list[str]:
    path = ROOT / "data-practices.json"
    schema_required = {
        "id",
        "name",
        "priority",
        "intent",
        "neutral_rule",
        "verification",
    }
    errors: list[str] = []
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list) or not data:
        return ["data-practices.json must contain a non-empty list"]
    for idx, item in enumerate(data, 1):
        if not isinstance(item, dict):
            errors.append(f"Practice #{idx} is not an object")
            continue
        missing = schema_required - set(item)
        if missing:
            errors.append(f"Practice #{idx} missing keys: {sorted(missing)}")
    return errors


def check_public_safety(files: list[Path]) -> list[str]:
    errors: list[str] = []
    for path in files:
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        rel = path.relative_to(ROOT)
        for name, pattern in SECRET_PATTERNS.items():
            if pattern.search(text):
                errors.append(f"Potential secret pattern {name}: {rel}")
        for name, pattern in INTERNAL_PATTERNS.items():
            if pattern.search(text):
                errors.append(f"Potential internal data pattern {name}: {rel}")
    return errors


def check_required_files() -> list[str]:
    required = [
        "README.md",
        "LICENSE",
        ".gitignore",
        "SECURITY.md",
        "CONTRIBUTING.md",
        "docs/ai/README.md",
        "docs/ai/rules.yaml",
        "docs/ai/rules.schema.json",
        "docs/evidence-index.md",
        "docs/compatibility-matrix.md",
        "verification/multi-agent-review.md",
    ]
    return [f"Missing required file: {rel}" for rel in required if not (ROOT / rel).exists()]


def main() -> int:
    files = iter_files()
    errors: list[str] = []
    errors.extend(check_required_files())
    errors.extend(check_json(files))
    errors.extend(check_rules_yaml())
    errors.extend(check_practices())
    errors.extend(check_public_safety(files))

    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Validation passed.")
    print(f"Checked {len(files)} files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
