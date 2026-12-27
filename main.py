"""Coffee Machine Slow: one Monday excuse in the machine's own voice."""

import os

EXCUSE = (
    "I'm not slow; the beans heard 'Monday' and hid behind the decaf, "
    "so I'm coaxing them from the hopper one coward at a time."
)


def output_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main():
    # One excuse, dripped out at exactly the speed the beans allow.
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
