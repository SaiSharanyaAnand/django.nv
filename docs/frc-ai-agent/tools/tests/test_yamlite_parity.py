#!/usr/bin/env python3
"""Regression test: the built-in YAML reader must agree with PyYAML.

Most students will run this tooling on a laptop with no PyYAML installed, so the
fallback parser in frcagent/yamlite.py is the code path that actually matters -- and a
divergence there is invisible until something silently stops working. (It happened
during development: bare `none` was parsed as null instead of the string "none", which
made every `mentor_gate: none` article fail validation and vanish from the index.)

Run:  python3 tests/test_yamlite_parity.py
Requires PyYAML to compare against; skips cleanly if it is absent.
"""

import re
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(TOOLS))

import frcagent.yamlite as Y  # noqa: E402

try:
    import yaml
except ImportError:
    print("SKIP: PyYAML not installed, nothing to compare against.")
    raise SystemExit(0)

FM_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n?", re.DOTALL)


def normalise(v):
    """Ignore differences that do not change meaning for this tooling."""
    if isinstance(v, dict):
        return {k: normalise(x) for k, x in v.items()}
    if isinstance(v, list):
        return [normalise(x) for x in v]
    if isinstance(v, str):
        # Folded-scalar paragraph joining and trailing newlines differ harmlessly.
        return " ".join(v.split())
    return str(v)


def compare(label: str, text: str) -> list[str]:
    expected = yaml.safe_load(text)
    Y._pyyaml = None
    actual = Y._parse(text)
    if not isinstance(expected, dict) or not isinstance(actual, dict):
        return [] if normalise(expected) == normalise(actual) else [
            f"{label}: top-level mismatch"
        ]
    problems = []
    for key in set(expected) | set(actual):
        if normalise(expected.get(key)) != normalise(actual.get(key)):
            problems.append(
                f"{label}: {key!r} pyyaml={expected.get(key)!r} ours={actual.get(key)!r}"
            )
    return problems


def main() -> int:
    problems: list[str] = []
    checked = 0

    # 1. Every source metadata card.
    for path in sorted((TOOLS / "sources").glob("*.yaml")):
        problems += compare(path.name, path.read_text(encoding="utf-8"))
        checked += 1

    # 2. Every knowledge-base front-matter block, demo and real.
    for root in (TOOLS / "examples" / "kb", TOOLS.parent / "knowledge-base"):
        for path in sorted(root.rglob("*.md")):
            if path.name.upper() in ("README.MD", "REJECTED.MD"):
                continue
            m = FM_RE.match(path.read_text(encoding="utf-8"))
            if m:
                problems += compare(path.name, m.group(1))
                checked += 1

    # 3. Specific values that have bitten us or plausibly could.
    tricky = """
gate_none: none
gate_quoted: "none"
真: null
explicit_null: null
tilde: ~
empty:
truthy: true
yes_value: yes
zero: 0
float_value: 2.5
negative: -3
date_value: 2026-01-15
version_like: 1.2.3
flow: [a, b, c]
empty_flow: []
colon_in_value: "ratio: 6.75"
hash_in_quotes: "id #7"
trailing_comment: 42  # a comment
"""
    problems += compare("tricky-scalars", tricky)
    checked += 1

    print(f"compared {checked} YAML block(s)")
    if problems:
        print("\nFAIL — the built-in reader disagrees with PyYAML:")
        for p in problems:
            print(f"  ✗ {p}")
        return 1
    print("PASS — built-in reader matches PyYAML on every block")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
