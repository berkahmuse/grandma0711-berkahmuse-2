#!/usr/bin/env python3
"""Explain a cloud / DevOps engineer to grandma in one sentence.

Angle: grandma's kitchen. The job is keeping other people's giant
kitchens running from far away, and getting woken up when a stove
dies in the middle of the night.
"""
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Fragments:
    opening: str
    duty: str
    trouble: str
    punchline: str


FRAGMENTS = Fragments(
    opening="Nek, saya menjaga dapur raksasa milik orang lain",
    duty="lewat komputer dari jauh",
    trouble="kalau kompornya mati tengah malam, saya dibangunkan menyalakannya lagi",
    punchline="padahal belum makan",
)


def compose(frag: Fragments = FRAGMENTS) -> str:
    """Join the fragments into exactly one sentence (no jargon)."""
    sentence = f"{frag.opening} {frag.duty}; {frag.trouble} {frag.punchline}."
    # One sentence: a single terminal period, nothing after it.
    assert sentence.endswith(".") and sentence.count(".") == 1
    return sentence


def main() -> None:
    text = compose()
    assert 1 <= len(text.encode("utf-8")) <= 200
    assert len(text.split()) <= 25
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
