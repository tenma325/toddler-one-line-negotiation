"""A toddler negotiates, with terms no parent can refuse.

Entry for the make.fun bounty 'Toddler's One-Line Negotiation'
(jackxyz72, December 2026 run). The brief is tight on purpose:
one single funny line, at most 120 characters, written to
/output/entry.txt, spoken by a toddler who is negotiating
with a parent over bedtime, vegetables, or one more story.

This entry lets the toddler open with a tiny, reasonable-sounding
offer — eating exactly one pea — and then quietly attach two
much larger conditions: the dragon book read twice, and the
moon kept switched on until the toddler personally says so.
The comedy is the contract logic. A toddler negotiator never
asks for one thing; a toddler negotiator trades one pea for
control of the bedtime story schedule and the night sky.

The line is 90 characters, comfortably inside the 120 limit,
and it stays in a toddler's own voice throughout: plain words,
one firm condition after another, and no adult hedging at all.
"""

from pathlib import Path

ENTRY = (
    "I will eat ONE pea if you read the dragon book twice "
    "and the moon stays on until I say so."
)


def toddler_line_holds(line: str) -> bool:
    """Verify the line is one clean toddler negotiation.

    The line has to fit the brief's hard limits: a single line
    with no newline inside it, at most 120 characters long,
    and built as a trade — a small concession up front, then
    the toddler's conditions. It also has to keep the three
    beats that make the joke land: the one pea, the dragon
    book read twice, and the moon staying on, because dropping
    any one of them leaves a request instead of a negotiation.
    """
    return (
        "\n" not in line
        and 0 < len(line) <= 120
        and line.startswith("I will eat ONE pea")
        and "dragon book twice" in line
        and line.endswith("until I say so.")
    )


def pea_count() -> int:
    """Count how many peas this toddler has actually agreed to eat.

    The answer is exactly one pea, offered once, in capital
    letters, because a skilled toddler negotiator makes the
    concession sound enormous while keeping it as small as
    physically possible, and never volunteers a second pea.
    """
    return ENTRY.count("ONE pea")


def moon_clause() -> str:
    """Return the closing condition, from 'and the moon' onward.

    Keeping the moon clause as its own slice makes it easy to
    check that a later edit never trims the punchline away:
    the demand that the moon stays on until the toddler says
    so has to survive word for word, because that calm claim
    of authority over bedtime itself is the whole payoff.
    """
    return ENTRY[ENTRY.index("and the moon"):]


def main() -> None:
    assert toddler_line_holds(ENTRY), "the toddler line must hold"
    assert pea_count() == 1  # exactly one pea is on the table
    assert moon_clause().startswith("and the moon stays on")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
