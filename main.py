#!/usr/bin/env python3
"""Five Seconds to Explain the Glass — make.fun one-liner.

The single sentence a house cat says in the five seconds after
sweeping a glass off the table, in the cat's own voice: no apology,
no confession, just the most convincing case it can make for itself.

The defence reframes the cat as physics' agent, not a criminal: the
glass picked its own doomed address (2 centimetres from the edge),
and the cat is merely the consequence. One concrete scene, one
hyper-specific detail, punch in the final clause.
"""

import os

ENTRY = "The glass chose to live 2 centimetres from the edge. I am not a murderer, I am a consequence."

assert len(ENTRY) <= 200, "entry exceeds the 200-character cap"


def main() -> None:
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
