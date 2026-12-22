import os

ENTRY_TEXT = (
    "Kitchen J'adore-Inspired Blend (10ml)\n\n"
    "Base (add first, let it settle a minute): musk 5 drops, vanilla 4 drops, cedar 3 drops, blackberry 3 drops.\n"
    "Heart (stir in next, the floral core): jasmine 5 drops, tuberose 4 drops, rose 4 drops, lily-of-the-valley 3 drops, freesia 3 drops, orchid 3 drops, plum 2 drops, violet 2 drops.\n"
    "Top (add last, for lift): bergamot 3 drops, mandarin 3 drops, pear 2 drops, peach 2 drops, melon 2 drops, magnolia 2 drops.\n"
    "Carrier: top up with perfumer's alcohol to 10ml total.\n\n"
    "Mixing order: blend the base notes into the alcohol first and let them bloom briefly, then stir in the heart notes, then finish with the top notes so their brightness floats over the floral heart. Cap tightly, rest 2 weeks in a dark cupboard, and shake gently once a day so it matures evenly. Patch-test a small dab on your inner arm and wait 24 hours before wearing."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
