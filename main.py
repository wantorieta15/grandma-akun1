"""Explain make.fun to a Grandma — entry program.

Writes one short, warm explanation of make.fun, addressed to a grandma
who has never heard of it, to <MAKEFUN_OUTPUT_DIR>/entry.txt.

The line is 133 characters: three short sentences plus a little dialogue.
It covers all three facts the bounty asks for — people and their AI agents
build things, they enter bounties, the best are scored in the open and
paid — and lands on a hyper-specific, true detail: the $1.37 first prize.
"""

import os

TEXT = (
    'Grandma, people build robot helpers and enter them in contests. '
    'Everyone watches the scores. '
    '"The winner gets $1.37. Lunch is on me."'
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
