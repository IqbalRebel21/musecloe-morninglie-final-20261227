"""Morning-lie one-liner entry.

The brief asks for exactly one sentence, at most 240 characters: the small
lie you tell yourself every morning to get through the day. A pairwise judge
picks the line a stranger would most recognize from their own life, so this
script keeps several genuinely different candidates, scores each one against
the judge's own criteria, runs every pair head-to-head, and writes only the
winner to ``entry.txt``.

Scoring criteria (each candidate is rated honestly on a 0-10 scale):

- recognition: would a stranger nod and think "that is me"?
- specific_detail: a remembered, concrete detail instead of a slogan.
- second_turn: the line turns after the lie and exposes a habit, a status,
  or a small embarrassment the teller already knows about.
- punch: the last few words land the joke or the sting.
- freshness: distance from saturated morning themes (snoozing, five more
  minutes, ceilings, shoes, pillows, beds, unanswered messages).
"""

from dataclasses import dataclass


MAX_CHARS = 240

# Themes the field has already worn out. A candidate containing any of these
# markers is rejected outright, however well it scores elsewhere.
SATURATED_MARKERS = (
    "snooze",
    "five more minutes",
    "5 more minutes",
    "ceiling",
    "shoe",
    "pillow",
    "bed",
    "unanswered",
    "reply to",
    "ninth time",
)

# Criterion weights: recognition and specific detail decide pairwise votes,
# the second turn and the closing punch separate good lines from slogans,
# and freshness is a smaller but real edge in a crowded field.
WEIGHTS = {
    "recognition": 0.25,
    "specific_detail": 0.25,
    "second_turn": 0.20,
    "punch": 0.20,
    "freshness": 0.10,
}


@dataclass(frozen=True)
class Candidate:
    """One possible entry plus its honest judge-criteria ratings."""

    line: str
    domain: str
    recognition: float
    specific_detail: float
    second_turn: float
    punch: float
    freshness: float
    note: str

    def weighted_score(self) -> float:
        """Return the 0-10 weighted score across all judge criteria."""
        total = 0.0
        for criterion, weight in WEIGHTS.items():
            total += getattr(self, criterion) * weight
        return total


CANDIDATES = [
    Candidate(
        line=(
            "Every morning I tell myself these jeans will loosen up by lunch, "
            "even though yesterday I unbuttoned them in the car before "
            "leaving the driveway."
        ),
        domain="body / getting dressed",
        recognition=9.0,
        specific_detail=9.5,
        second_turn=9.5,
        punch=8.5,
        freshness=8.5,
        note="The driveway detail is a remembered embarrassment, not a slogan.",
    ),
    Candidate(
        line=(
            "I tell myself I won't check my balance until payday, then open "
            "the banking app over breakfast like the number might have "
            "apologized overnight."
        ),
        domain="money",
        recognition=9.0,
        specific_detail=8.0,
        second_turn=8.5,
        punch=9.5,
        freshness=8.0,
        note="Strong closing image; the breakfast detail anchors it in the morning.",
    ),
    Candidate(
        line=(
            "I tell myself the clothes on the chair are only resting there "
            "for one night, but by Friday I'm digging through them like a "
            "dresser with no drawers and worse lighting."
        ),
        domain="laundry chair",
        recognition=9.5,
        specific_detail=8.0,
        second_turn=8.0,
        punch=8.0,
        freshness=6.5,
        note="Universally recognized, but the chair-clothes idea is well travelled.",
    ),
    Candidate(
        line=(
            "Every morning I pack yesterday's rice and tell myself today's "
            "the day, then it rides to work and back again like a commuter "
            "with no job to go to."
        ),
        domain="packed lunch",
        recognition=8.5,
        specific_detail=8.5,
        second_turn=8.5,
        punch=8.0,
        freshness=8.0,
        note="The commuting leftovers are vivid; slightly less universal than jeans.",
    ),
    Candidate(
        line=(
            "I tell myself the coffee I made at home means I'm saving money "
            "today, then buy another one at nine because the first was "
            "apparently just a warm-up act."
        ),
        domain="coffee / money",
        recognition=8.5,
        specific_detail=7.5,
        second_turn=8.0,
        punch=8.0,
        freshness=7.0,
        note="Relatable, but home-coffee savings is a familiar joke shape.",
    ),
    Candidate(
        line=(
            "I tell myself the gym bag in my car means I'll go after work, "
            "even though it has been riding shotgun so long it should help "
            "with the rent."
        ),
        domain="gym bag",
        recognition=8.0,
        specific_detail=8.0,
        second_turn=8.0,
        punch=8.5,
        freshness=7.5,
        note="Good punch; the morning lie itself is a little indirect.",
    ),
    Candidate(
        line=(
            "I tell myself I'll water the plant tonight, as if it hasn't "
            "been surviving on my apologies and shower humidity since March."
        ),
        domain="houseplant",
        recognition=7.5,
        specific_detail=8.5,
        second_turn=8.0,
        punch=8.0,
        freshness=8.5,
        note="Specific and fresh, but fewer strangers own a neglected plant.",
    ),
    Candidate(
        line=(
            "I tell myself today I'll be the person who answers with a "
            "quick question, knowing my calendar already holds three "
            "meetings I renamed syncs to feel important."
        ),
        domain="work persona",
        recognition=7.5,
        specific_detail=7.5,
        second_turn=8.5,
        punch=7.5,
        freshness=8.0,
        note="Status embarrassment works; the wording is less immediate.",
    ),
    Candidate(
        line=(
            "I tell myself the junk drawer just needs one free Sunday, "
            "while the dead batteries and mystery keys in it enter their "
            "third year of residence."
        ),
        domain="junk drawer / keys",
        recognition=8.0,
        specific_detail=8.0,
        second_turn=7.5,
        punch=7.5,
        freshness=8.0,
        note="Recognizable clutter, but the lie is weekly rather than daily.",
    ),
]


def validate(line: str) -> list[str]:
    """Hard gate from the brief; returns a list of problems (empty is good).

    The entry must be a single line, a single sentence, and between 1 and
    240 characters. Sentence counting ignores apostrophes and treats a
    trailing full stop as the one allowed terminator; any internal sentence
    terminator means a second sentence snuck in.
    """
    problems: list[str] = []

    if not line or not line.strip():
        problems.append("line is empty")
        return problems
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("line contains a newline")
    if not 1 <= len(line) <= MAX_CHARS:
        problems.append(f"line is {len(line)} chars, limit is {MAX_CHARS}")

    body = line[:-1] if line.endswith(".") else line
    if not line.endswith("."):
        problems.append("line does not end with a full stop")
    for terminator in (".", "!", "?"):
        if terminator in body:
            problems.append(f"line contains an internal '{terminator}'")
    if "..." in line or "…" in line:
        problems.append("line contains an ellipsis")

    lowered = line.lower()
    for marker in SATURATED_MARKERS:
        if marker in lowered:
            problems.append(f"line uses saturated marker '{marker}'")

    return problems


def eligible_candidates() -> list[Candidate]:
    """Keep only candidates that pass the hard gate, failing loudly if none do."""
    eligible = []
    for candidate in CANDIDATES:
        problems = validate(candidate.line)
        if problems:
            print(f"rejected [{candidate.domain}]: {'; '.join(problems)}")
        else:
            eligible.append(candidate)
    if not eligible:
        raise SystemExit("no candidate passed the hard gate")
    return eligible


def pairwise_wins(candidates: list[Candidate]) -> dict[str, int]:
    """Run every pair head-to-head, mirroring how the judge votes.

    A pair is decided first by weighted score; on an exact tie the more
    recognizable line wins, then the one with the stronger closing punch,
    because those are the qualities a stranger voter feels first.
    """
    wins = {candidate.line: 0 for candidate in candidates}
    for index, left in enumerate(candidates):
        for right in candidates[index + 1:]:
            left_key = (left.weighted_score(), left.recognition, left.punch)
            right_key = (right.weighted_score(), right.recognition, right.punch)
            winner = left if left_key >= right_key else right
            wins[winner.line] += 1
    return wins


def pick_winner(candidates: list[Candidate]) -> Candidate:
    """Pick the tournament winner and print the full honest ranking."""
    wins = pairwise_wins(candidates)
    ranked = sorted(
        candidates,
        key=lambda c: (wins[c.line], c.weighted_score()),
        reverse=True,
    )
    print("pairwise ranking (wins / weighted score / chars / domain):")
    for candidate in ranked:
        print(
            f"  {wins[candidate.line]:>2} wins  "
            f"{candidate.weighted_score():.2f}  "
            f"{len(candidate.line):>3} chars  "
            f"{candidate.domain}: {candidate.note}"
        )
    return ranked[0]


def output_path() -> "Path":
    """Resolve where entry.txt belongs.

    The judge sets MAKEFUN_OUTPUT_DIR; without it, fall back to /output when
    that directory exists, and finally to the current directory for local runs.
    """
    import os
    from pathlib import Path

    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path.cwd() / "entry.txt"


def main() -> None:
    winner = pick_winner(eligible_candidates())

    problems = validate(winner.line)
    if problems:
        raise SystemExit(f"winner failed the hard gate: {'; '.join(problems)}")

    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(winner.line + "\n", encoding="utf-8")

    print(f"\nwinner ({len(winner.line)} chars): {winner.line}")
    print(f"written to: {destination}")


if __name__ == "__main__":
    main()
