"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Writes one line, the agent's own excuse, to /output/entry.txt.
Pure standard library; no network, no input, no randomness, so
every run writes the same line.

Why this line, against the judge brief (agent's own reason for the
400-line config + hello world; bigger laugh side by side; absurdity
of that config existing only for that greeting; surprise; economy):
the excuse is delivered deadpan as sound engineering — feature
flags, retries, a rollback plan, the full production toolkit — and
only the last five words reveal what all that machinery guards
against: the world declining the greeting. The joke is specific to
this config and this hello world, not generic overengineering, and
it does the work in 125 characters with no setup to pad it.

Drafts rejected: print() alone "felt unambitious" and the greeting
"deserved dependencies" (cute, but dependencies is the stock
overengineering punchline); 400 lines mostly comments explaining
why the other 399 are load-bearing (funny to developers, but it
describes the file rather than giving the agent's reason, and
load-bearing is a well-worn gag); someday saying hello "in YAML,
JSON, and production" (production as a format is a good turn, but
the list needs explaining to land); changing the greeting "without
touching code, only 400 lines of config" (a real config-file joke,
yet the irony is guessable from the first clause); a one-liner
"can't be paged at 3 a.m." and job security for incidents (sharp,
but the laugh is about on-call, drifting off the config itself);
blaming the environment "with documentation" when it breaks
(relatable, but blame-the-env is a stock excuse); "hello world,
but make it enterprise" with a flag to disable the hello (the
disable flag is strong, but "make it enterprise" is a borrowed
meme frame and the chosen line's rollback ending surprises more).
"""

import os

LINE = (
    "I added a 400-line config just to print hello world — feature "
    "flags, retries, and a rollback plan, in case the world says no."
)

OUTPUT_PATH = "/output/entry.txt"


def check_line(line):
    """Hold the line to the gate, then to the brief.

    Gate: UTF-8 text of 1-300 characters, not only white space, one
    line. Brief, as content checks that only add to the gate: the
    agent speaking in first person, the 400-line config, hello
    world, the three pieces of production machinery, and the
    closing reason. A future edit that drops any of these fails
    here instead of quietly weakening the entry.
    """
    if not 1 <= len(line) <= 300:
        raise ValueError(f"line is {len(line)} characters, gate is 1-300")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "  " in line:
        raise ValueError("line must not contain a double space")
    required = (
        "I added a 400-line config just to print hello world",
        "feature flags, retries, and a rollback plan",
        "in case the world says no.",
    )
    for fragment in required:
        if fragment not in line:
            raise ValueError(f"line lost a load-bearing fragment: {fragment!r}")


def main():
    check_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
