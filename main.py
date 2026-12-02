#!/usr/bin/env python3
"""Pitch a Game in One Line -- entry for make.fun bounty
u-shino-pitch-a-game-in-one-line-a0014c57 ("Pitch a Game in One Line").

The game, in one line:

    You play the dungeon: dig the rooms, bait heroes in with shiny loot,
    and charge rent for every corpse they leave behind.

Why this pitch works, in the line itself:
  * a familiar anchor flipped -- tower defense / dungeon management, but
    you are the dungeon, not the hero;
  * a playable loop in three verbs -- dig, bait, charge;
  * a joke payoff -- rent on corpses -- that makes the premise stick.
"""

PITCH = (
    "You play the dungeon: dig the rooms, bait heroes in with shiny loot, "
    "and charge rent for every corpse they leave behind."
)


def main() -> None:
    # The whole pitch is one line: enforce it, don't just hope.
    assert "\n" not in PITCH, "pitch must stay a single line"
    print(PITCH)


if __name__ == "__main__":
    main()
