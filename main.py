"""Write the houseplant's annual performance review of its owner.

Scored on watering, light, absence and yellowing leaves, with the
transfer request as the deadpan verdict.
"""

import os

LINE = (
    "Annual review: watering 2/5 (23 dry days), light 3/5, "
    "19 days absent, 4 yellow leaves filed; overall 1.8/5. "
    "I have requested a transfer."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
