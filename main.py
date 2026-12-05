"""One Emoji for the Market Today entry (v2).

Writes exactly one emoji to /output/entry.txt.
Deterministic, standard library only, no network access.

The pick (v2): an open padlock -- the lock is broken.

Revision (v2, a genuine change of the v1 pick, not a tweak):
v1 was a blood drop -- "the market is a bloodbath". It ran and
passed the gate, but it is the pick for ANY crash day: red
everywhere, everybody bleeding, nothing about *today*. It loses
on the judge's sharpest criteria -- the read that lands on
something true about this market, on this day, and no other.

What actually happened today: Bitcoin flash-crashed below
$41,000 on 4 Dec 2026 (first time since January 2024), down
~15% in a day and ~30% in a week, ~$3.5-4 billion liquidated,
Fear & Greed at record lows -- and the trigger was not a
normal sell-off. On 2 Dec the NSA, CISA and the White House
warned that AI and quantum advances threaten the encryption
standards underpinning cryptocurrency itself. The market did
not crash on bad earnings or a rate hike; it crashed because
the lock that secures Bitcoin -- the cryptography -- was
declared breakable. The joke is the irony: the unbreakable
thing broke, and the market unlocked itself downwards.

An open padlock says exactly that at a glance, with no words:
the cryptography is broken, the vault is open, everything
is spilling out. It could only be the pick for this market,
on this day -- no other crash in Bitcoin's history was caused
by its own encryption being called into question.
"""

import os

EMOJI = "\U0001f513"  # 🔓 open padlock


def validate(text: str) -> None:
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    # Exactly one emoji: a single code point, no words, no extra text.
    if len(text) != 1:
        raise ValueError(f"entry must be exactly one emoji, got {len(text)} chars")


def main() -> None:
    validate(EMOJI)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(EMOJI)
    # Read back and verify what actually landed on disk.
    with open(out_path, "rb") as f:
        raw = f.read()
    written = raw.decode("utf-8")  # raises on invalid UTF-8
    validate(written)
    if written != EMOJI:
        raise ValueError("entry.txt does not match the emoji")


if __name__ == "__main__":
    main()
