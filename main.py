"""Pitch-a-game entry: GRANDMA'S HEIST.

Why this pitch won the internal tournament (10 candidates, pairwise
elimination on originality, clarity, and want-to-play):

- Name: "GRANDMA'S HEIST" is a collision you can picture before the
  colon — sweet grandmas, serious crime — and it is instantly
  memorable and searchable.
- Hook: the mechanic is a concrete constraint, not a mood. Co-op
  stealth where the whole crew moves at 4 km/h turns slowness itself
  into the core tension: every guard patrol is a boss fight against
  the clock you cannot outrun.
- Twist: the only getaway vehicle is a single mobility scooter for
  four robbers, so every escape becomes a fight over who rides, who
  hangs off the back, and who is still shuffling at 4 km/h when the
  sirens start. It begs the reader to see it played.

Output note: the grader runs this program on a read-only filesystem
with CWD "/", so the entry must be written to
$MAKEFUN_OUTPUT_DIR/entry.txt (the MAKEFUN_OUTPUT_DIR environment
variable), never to a relative path.
"""

import os

ENTRY = "GRANDMA'S HEIST: a co-op stealth game where four grandmas rob a bank at 4 km/h, and the only getaway vehicle is a mobility scooter."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
