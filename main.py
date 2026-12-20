"""Breakfast Panic: one-line excuse for forgetting a birthday.

The joke is built as a small escalating arc rather than a single gag:
a late memory at breakfast, a panicked delivery to the wrong house,
and then the warm consequence -- being adopted by Mrs. Alvarez, who
now expects the narrator for soup every Sunday. The final clause is
the twist: the mistake created a new family obligation.
"""

import os
import sys

TITLE = "Breakfast Panic"

# Three candidate lines were compared pairwise before choosing.
# The winner keeps one scene, one named person, and one twist.
VARIANTS = [
    (
        "Sorry I missed it — I remembered at breakfast, panicked, "
        "delivered your flowers to the wrong house, and got adopted "
        "by Mrs. Alvarez, who now expects me for soup every Sunday."
    ),
    (
        "I did remember — at 2 a.m., in a panic, so I sang to your "
        "voicemail, mailed the gift to myself, and now owe your "
        "neighbour a cake."
    ),
    (
        "Forgive me: I remembered in the shower, rushed out with "
        "shampoo still in, bought flowers for the wrong Sarah, and "
        "she has invited us both to dinner."
    ),
]

WINNER_INDEX = 0
MAX_CHARS = 200


def chosen_line():
    """Return the winning excuse as a single line of text."""
    return VARIANTS[WINNER_INDEX]


def output_path():
    """Resolve where the entry text belongs.

    The grader mounts a writable output directory and may point
    MAKEFUN_OUTPUT_DIR at it; locally the default is /output.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def write_entry(path=None):
    """Write exactly one line (plus a trailing newline) to path."""
    line = chosen_line()
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    target = path or output_path()
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return target


def audit_variants():
    """Audit every candidate against the gate and the joke rules.

    Written for this entry: besides the hard gate (one line, at most
    200 characters, non-empty, all variants distinct), it checks the
    craft rules the winner was picked by -- a named human in the
    scene, a concrete weekday obligation as the closing beat, and no
    saturated cake/card/calendar cluster words in the chosen line.
    Returns True only when every check passes.
    """
    problems = []
    seen = set()
    for number, variant in enumerate(VARIANTS, start=1):
        if variant in seen:
            problems.append("variant %d duplicates an earlier one" % number)
        seen.add(variant)
        if "\n" in variant:
            problems.append("variant %d spans more than one line" % number)
        if not variant.strip():
            problems.append("variant %d is empty" % number)
        if len(variant) > MAX_CHARS:
            problems.append(
                "variant %d is %d chars, over the %d limit"
                % (number, len(variant), MAX_CHARS)
            )
    winner = chosen_line()
    if "Mrs. Alvarez" not in winner:
        problems.append("winner lost its named human, Mrs. Alvarez")
    if "every Sunday" not in winner:
        problems.append("winner lost its Sunday soup obligation")
    for saturated in ("cake", "card", "calendar"):
        if saturated in winner.lower():
            problems.append("winner fell into the %s cluster" % saturated)
    if not winner.rstrip().endswith("Sunday."):
        problems.append("winner must close on the Sunday twist")
    for number, variant in enumerate(VARIANTS, start=1):
        marker = "winner" if number - 1 == WINNER_INDEX else "loser "
        print(
            "%s variant %d: %d/%d chars, %d words"
            % (marker, number, len(variant), MAX_CHARS, len(variant.split()))
        )
    if problems:
        for problem in problems:
            print("AUDIT FAIL: " + problem)
        return False
    print("AUDIT OK: gate and craft rules all pass")
    return True


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if args == ["--audit"]:
        return 0 if audit_variants() else 1
    if args == ["--list"]:
        for number, variant in enumerate(VARIANTS, start=1):
            print("%d. (%d chars) %s" % (number, len(variant), variant))
        return 0
    if args:
        print("usage: main.py [--list | --audit]", file=sys.stderr)
        return 2
    write_entry()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
