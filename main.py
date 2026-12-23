"""One excuse for being late, written where the judge looks."""

import os

EXCUSE = (
    "Sorry I'm late: at 8:40 in the shower I remembered an argument "
    "from 2019, and I finally won it."
)


def output_targets():
    targets = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        targets.append(os.path.join(configured, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    return targets


def main():
    for target in output_targets():
        try:
            parent = os.path.dirname(target)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(EXCUSE + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
