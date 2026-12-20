#!/usr/bin/env python3
"""Write the entry sentence for One Packet, One Genius Upgrade."""

from pathlib import Path

ENTRY = (
    "Whisk the hot seasoning broth into a raw egg yolk and sesame oil, "
    "then toss the noodles through it until every strand turns glossy, "
    "silky, and rich as carbonara."
)


def main() -> None:
    # Competition gate: one English sentence, 1-180 characters.
    assert 1 <= len(ENTRY) <= 180
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
