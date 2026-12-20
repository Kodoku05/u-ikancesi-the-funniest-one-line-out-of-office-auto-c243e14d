"""Write the funniest one-line out-of-office auto-reply.

The judge compares auto-replies two at a time: first it must read as a
real away message, then instant laugh, punchiness, timing, and
originality decide. Each candidate below was drafted against that
brief; this program scores them on the same signals -- a clear
absence, a high-status victim, a concrete scene, and a deadpan closing
twist -- and writes the winner to /output/entry.txt.
"""

from pathlib import Path

MAX_CHARS = 200

CANDIDATES = [
    "I'm out until Monday. If it's urgent, ask my boss \u2014 I told him "
    "this auto-reply was his idea, so he's currently in a meeting "
    "defending it to the CEO.",
    "Out of office until Monday: my inbox is now a museum, please do "
    "not tap the glass or feed the unread emails.",
    "I'm away and unreachable, which is also my strategy in meetings, "
    "so honestly nothing about your Monday has changed.",
    "Out until Friday. For urgent matters, please panic quietly and "
    "schedule the panic for my return.",
    "I'm on leave: my laptop is closed, my phone is off, and my "
    "houseplant has been promoted to acting manager.",
]

# Signals the brief rewards, weighted by how hard they land in a
# head-to-head read: the twist counts most, the victim next.
ABSENCE_WORDS = ("out until", "out of office", "i'm away", "on leave")
STATUS_WORDS = ("boss", "CEO", "manager")
SCENE_WORDS = ("meeting", "museum", "glass", "laptop", "houseplant")
TWIST_WORDS = ("defending", "museum", "strategy", "panic", "promoted")


def score(line: str) -> int:
    """Rate one auto-reply; a line with no absence scores zero."""
    lowered = line.lower()
    if not any(word in lowered for word in ABSENCE_WORDS):
        return 0
    points = 0
    points += 3 * sum(word in line for word in STATUS_WORDS)
    points += 2 * sum(word in lowered for word in SCENE_WORDS)
    points += 4 * sum(word in lowered for word in TWIST_WORDS)
    # Ending on the highest-status name (the CEO) lands the punchline last.
    if line.rstrip(".").endswith("CEO"):
        points += 5
    return points


def pick_winner(candidates: list[str]) -> str:
    """Return the highest-scoring candidate inside the length gate."""
    legal = [c for c in candidates if 1 <= len(c) <= MAX_CHARS]
    if not legal:
        raise ValueError("no candidate fits the 200-character gate")
    return max(legal, key=score)


def main() -> None:
    winner = pick_winner(CANDIDATES)
    assert "\n" not in winner, "the auto-reply must stay on one line"
    assert len(winner) <= MAX_CHARS, "the auto-reply must fit the gate"
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(winner + "\n", encoding="utf-8")
    except OSError:
        # Local run outside the grader sandbox: keep the same layout.
        local_dir = Path("out")
        local_dir.mkdir(parents=True, exist_ok=True)
        (local_dir / "entry.txt").write_text(winner + "\n", encoding="utf-8")
    print(f"{len(winner)} chars: {winner}")


if __name__ == "__main__":
    main()
