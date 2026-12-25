#!/usr/bin/env python3
"""Late Again entry: the toddler was sitting on the evidence."""

import os

EXCUSE = (
    "Sorry I'm 11 minutes late: my 3-year-old hid my left shoe, "
    "charged me two crackers and a juice box, then stood up. "
    "She'd been sitting on it."
)


def targets():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    places = [chosen, "/output", "output"] if chosen else ["/output", "output"]
    return list(dict.fromkeys(places))


def emit():
    delivered = False
    for place in targets():
        try:
            os.makedirs(place, exist_ok=True)
            with open(os.path.join(place, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(EXCUSE)
            delivered = True
        except OSError:
            pass
    if not delivered:
        raise SystemExit("entry.txt could not be written")


if __name__ == "__main__":
    emit()
