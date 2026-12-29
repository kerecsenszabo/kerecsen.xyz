#!/usr/bin/env python3
"""Fail if tracked repository files contain credentials or absolute home paths.

Public CV contact details are intentional on this site and are not flagged.
Run: python3 scripts/secret_scan.py
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOME_PATH_RE = re.compile(r"(?:/Users/|/home/|[A-Za-z]:\\Users\\)[A-Za-z0-9._-]+")
SECRET_PATTERNS = (
    ("private key", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    (
        "GitHub token",
        re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b"),
    ),
    ("API key", re.compile(r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_-]{20,}\b")),
    ("AWS access key", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b")),
    (
        "JWT",
        re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{8,}\b"),
    ),
    (
        "credential",
        re.compile(
            r"(?i)\b(?:password|passwd|pwd|api[_-]?key|access[_-]?token|secret[_-]?key"
            r"|client[_-]?secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-./+]{8,}"
        ),
    ),
)
BINARY_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".ico", ".webp", ".woff", ".woff2"}
MAX_FILE_BYTES = 2_000_000


def mask(value: str) -> str:
    if len(value) <= 6:
        return value[0] + "***"
    return f"{value[:3]}***{value[-2:]}"


def main() -> int:
    result = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, check=True, capture_output=True, text=True
    )
    findings: list[str] = []
    scanned = 0
    for relpath in (line for line in result.stdout.splitlines() if line.strip()):
        path = ROOT / relpath
        if not path.is_file() or path.suffix.lower() in BINARY_SUFFIXES:
            continue
        if path.stat().st_size > MAX_FILE_BYTES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        scanned += 1
        for number, line in enumerate(text.splitlines(), start=1):
            for match in HOME_PATH_RE.finditer(line):
                findings.append(f"{relpath}:{number}: absolute home path: {mask(match.group(0))}")
            for kind, pattern in SECRET_PATTERNS:
                match = pattern.search(line)
                if match:
                    findings.append(f"{relpath}:{number}: {kind}: {mask(match.group(0))}")
    if findings:
        for finding in findings:
            print(finding, file=sys.stderr)
        print(f"Secret scan failed: {len(findings)} finding(s).", file=sys.stderr)
        return 1
    print(f"Secret scan passed: {scanned} file(s) scanned.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
