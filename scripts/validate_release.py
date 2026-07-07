#!/usr/bin/env python3
"""Validate the private PeerMathDial release directory before upload."""

import hashlib
import json
import os
import re
import sys


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_DIR = os.path.join(ROOT, "data")

FORBIDDEN_PATTERNS = [
    r"/projects/",
    r"/home/",
    r'"source_file"\s*:',
    r"master_mapping",
    r"anonymization_key",
    r"raw_name",
    r"\bMrs\.?\s+[A-Z]",
    r"\bMiss\s+[A-Z]",
    r"\bMs\.?\s+[A-Z]",
    r"\bMr\.?\s+[A-Z]",
]

REQUIRED_FILES = [
    "README.md",
    "DATASET_CARD.md",
    "LICENSE",
    "data/conversations.jsonl",
    "data/students.jsonl",
    "data/tasks.json",
    "data/action_taxonomy.json",
    "docs/data_schema.md",
    "docs/privacy_audit.md",
]


def read_text(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def validate_jsonl(path, expected_rows=None):
    rows = 0
    with open(path, "r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            if not line.strip():
                continue
            try:
                json.loads(line)
            except json.JSONDecodeError as exc:
                raise RuntimeError(f"{path}:{line_no}: invalid JSONL: {exc}")
            rows += 1
    if expected_rows is not None and rows != expected_rows:
        raise RuntimeError(f"{path}: expected {expected_rows} rows, found {rows}")
    return rows


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    errors = []

    for rel in REQUIRED_FILES:
        if not os.path.exists(os.path.join(ROOT, rel)):
            errors.append(f"missing required file: {rel}")

    try:
        validate_jsonl(os.path.join(DATA_DIR, "conversations.jsonl"), 55)
        validate_jsonl(os.path.join(DATA_DIR, "students.jsonl"), 27)
        turns_path = os.path.join(DATA_DIR, "turns.jsonl")
        if os.path.exists(turns_path):
            validate_jsonl(turns_path, 6406)
    except Exception as exc:
        errors.append(str(exc))

    checksums_path = os.path.join(DATA_DIR, "checksums.sha256")
    if os.path.exists(checksums_path):
        for line in read_text(checksums_path).splitlines():
            if not line.strip():
                continue
            expected, filename = line.split("  ", 1)
            path = os.path.join(DATA_DIR, filename)
            if not os.path.exists(path):
                errors.append(f"checksum target missing: {filename}")
            elif sha256(path) != expected:
                errors.append(f"checksum mismatch: {filename}")

    searchable = []
    for root, _, files in os.walk(ROOT):
        if ".git" in root.split(os.sep):
            continue
        for name in files:
            if os.path.abspath(os.path.join(root, name)) == os.path.abspath(__file__):
                continue
            if name.endswith((".json", ".jsonl", ".csv", ".md", ".txt", ".py", ".sha256", "LICENSE")):
                searchable.append(os.path.join(root, name))

    for path in searchable:
        text = read_text(path)
        for pattern in FORBIDDEN_PATTERNS:
            if re.search(pattern, text):
                errors.append(f"forbidden pattern {pattern!r} found in {os.path.relpath(path, ROOT)}")

    if errors:
        print("Validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print("Release validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
