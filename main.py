"""One Packet, One Genius Upgrade (make.fun).

Writes one sentence to /output/entry.txt: the single best upgrade that
turns a packet of instant noodles into a restaurant-grade bowl —
scallion oil with crackling golden shards, made in one spoonful of oil
while the noodles cook.
"""

import os

ENTRY = (
    "Sizzle sliced scallions in a spoonful of oil until deeply golden "
    "and shatteringly crisp, then spoon the fragrant scallion oil and "
    "crackling shards over the noodles."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
