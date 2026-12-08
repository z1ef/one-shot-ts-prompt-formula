#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes a reusable prompt formula to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output): the text a developer pastes to an AI coding agent to
produce a clean, zero-bug TypeScript app in a single pass.

Python 3.13 stdlib only, no network, deterministic output.
"""

import os

FORMULA = """Build [APP]: [one-line purpose] for [users]. Stack: [STACK]. You are a senior staff engineer shipping production code in one pass: no placeholders, TODOs, stubs.

Non-negotiable:
- strict mode; every value typed. No any, unknown casts, @ts-ignore, @ts-expect-error, or ! assertions. Use unknown + narrowing; exhaustive switch ends in never.
- Fallible calls return Result<T,E> or throw a typed error. No silent or empty catch. Validate input at the boundary; fail fast, clearly.
- Tests: one file per module - happy path, each error branch, one edge case; all green first.
- tsc --noEmit, eslint: zero errors. Fix code, never loosen config.

Before you call it shipped, prove it:
1. Paste clean build, lint, and test output.
2. Map each requirement to its file:line.
3. List what you did not verify and what could still break.

Fill in [APP], [STACK], [DATA: in-memory | API <url>], [AUTH: none | <scheme>]. Variants: 'minimal' = one file; 'strictest' = +100% branch coverage."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
