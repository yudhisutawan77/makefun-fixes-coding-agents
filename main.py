#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single pasteable system-prompt sentence that closes the
hallucinated-API + broken-verification loop: an agent may not call
anything it has not confirmed exists, and may not claim completion
without running the tests and quoting what it observed.
"""

import os
import sys

SENTENCE = (
    "Never call an API, function, or flag you have not confirmed exists "
    "in this codebase, and never claim the work is done until you have "
    "run the tests and quoted the result."
)

FALLBACK_OUTPUT = "/output/entry.txt"


def resolve_output_path():
    """Pick where the entry text goes.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    -> /output/entry.txt -> cwd/entry.txt (last resort).
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return os.path.join(output_dir, "entry.txt")

    return FALLBACK_OUTPUT


def validated_sentence():
    """The entry must stay one line and under 200 characters."""
    text = SENTENCE.strip()
    if "\n" in text or len(text) >= 200:
        raise ValueError("entry sentence must be a single line under 200 chars")
    return text


def main():
    target = resolve_output_path()
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    text = validated_sentence()
    try:
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
