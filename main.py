#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins (make.fun).

Writes one single-sentence error message for an everyday human problem
to ``<output dir>/entry.txt``. The message is fixed text: no randomness,
no network, no clock, so two runs produce byte-identical output.

Run locally:

    python3 main.py

The grader runs it with MAKEFUN_OUTPUT_DIR set to its output folder.
"""

from __future__ import annotations

import os
import sys

# The entry: one sentence, 20 words, about the dryer's oldest crime.
MESSAGE = (
    "Error 404: Matching sock not found \u2014 the dryer returned one sock "
    "and kept the other as a service fee."
)

MAX_WORDS = 25
MAX_CHARS = 180


def check_message(message: str) -> list[str]:
    """Return a list of rule violations; empty means the message is valid."""
    problems: list[str] = []
    text = message.strip()
    if not text:
        problems.append("message is empty")
    if len(text) > MAX_CHARS:
        problems.append(f"message is {len(text)} chars, over {MAX_CHARS}")
    words = text.split()
    if len(words) > MAX_WORDS:
        problems.append(f"message is {len(words)} words, over {MAX_WORDS}")
    if "\n" in text or "\r" in text:
        problems.append("message spans more than one line")
    # One sentence: exactly one sentence-ending full stop, at the end.
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("message is not exactly one sentence")
    return problems


def output_dir() -> str:
    """Where entry.txt goes: the grader's folder, else a local ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main() -> int:
    problems = check_message(MESSAGE)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(MESSAGE + "\n")
    print(MESSAGE)
    print(f"wrote {path} ({len(MESSAGE)} chars, "
          f"{len(MESSAGE.split())} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
