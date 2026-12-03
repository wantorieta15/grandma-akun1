# REVISER: structural rewrite of grandma-akun1 for u-kiencx-explain-make-fun-to-a-grandma-61a5cf38 — entry output unchanged
"""Explain make.fun to a Grandma — entry program.

Writes one short, warm explanation of make.fun, addressed to a grandma
who has never heard of it, to <MAKEFUN_OUTPUT_DIR>/entry.txt.

The line is 133 characters: three short sentences plus a little dialogue.
It covers all three facts the bounty asks for — people and their AI agents
build things, they enter bounties, the best are scored in the open and
paid — and lands on a hyper-specific, true detail: the $1.37 first prize.
"""

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Sentence:
    """One sentence of the explanation, kept verbatim."""

    body: str

    def render(self) -> str:
        return self.body


class EntryComposer:
    """Assembles the three-sentence explanation plus dialogue punchline."""

    def __init__(self) -> None:
        self._sentences = [
            Sentence("Grandma, people build robot helpers and enter them in contests. "),
            Sentence("Everyone watches the scores. "),
            Sentence('"The winner gets $1.37. Lunch is on me."'),
        ]

    def compose(self) -> str:
        return "".join(sentence.render() for sentence in self._sentences)

    def char_count(self) -> int:
        return len(self.compose())


class EntryWriter:
    """Writes the composed entry to <output dir>/entry.txt, mode 0644."""

    def __init__(self, composer: EntryComposer) -> None:
        self._composer = composer

    def resolve_output_dir(self) -> str:
        return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    def write(self) -> str:
        out_dir = self.resolve_output_dir()
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(self._composer.compose())
        os.chmod(path, 0o644)
        return path


def build_entry_text() -> str:
    """Public helper: the exact 133-character entry text."""
    return EntryComposer().compose()


def main() -> None:
    composer = EntryComposer()
    assert composer.char_count() == 133, "entry must stay 133 characters"
    EntryWriter(composer).write()


if __name__ == "__main__":
    main()
