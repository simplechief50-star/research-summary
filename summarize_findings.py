#!/usr/bin/env python3
"""Read research findings JSON and print a formatted terminal summary."""
from __future__ import annotations

import json
import os
import sys
import textwrap
from pathlib import Path

DEFAULT_PATH = Path.home() / "hermes-shared" / "research_human_facing_tools_findings.json"


def wrap(text: str, indent: str = "    ", width: int = 92) -> str:
    return textwrap.fill(
        text,
        width=width,
        initial_indent=indent,
        subsequent_indent=indent,
        break_long_words=False,
        break_on_hyphens=False,
    )


def hr(char: str = "=", width: int = 96) -> str:
    return char * width


def summarize(path: Path) -> int:
    if not path.exists():
        print(f"ERROR: file not found: {path}", file=sys.stderr)
        return 1

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"ERROR: invalid JSON in {path}: {e}", file=sys.stderr)
        return 2

    topic = data.get("topic", "(no topic)")
    summary = data.get("summary", "")
    findings = data.get("key_findings", []) or []
    recommended = data.get("recommended_approach", "")
    sources = data.get("sources", []) or []

    print(hr("="))
    print(f"RESEARCH SUMMARY: {topic}")
    print(f"Source file:     {path}")
    print(hr("="))

    if summary:
        print("\nOVERVIEW")
        print(hr("-"))
        print(wrap(summary))

    if findings:
        print(f"\nKEY FINDINGS ({len(findings)})")
        print(hr("-"))
        for i, f in enumerate(findings, 1):
            label = f"  [{i:>2}] "
            print(label + wrap(str(f), indent="       ").lstrip())
            print()

    if recommended:
        print("RECOMMENDED APPROACH")
        print(hr("-"))
        print(wrap(recommended))

    if sources:
        print(f"\nSOURCES ({len(sources)})")
        print(hr("-"))
        for i, s in enumerate(sources, 1):
            print(f"  {i:>2}. {s}")

    print("\n" + hr("="))
    return 0


def main() -> int:
    path = Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else DEFAULT_PATH
    return summarize(path)


if __name__ == "__main__":
    raise SystemExit(main())
