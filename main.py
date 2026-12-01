"""Sell ice to a penguin, in one line.

The pitch sells status, not cold: the penguin already stands on free
ice, so the only thing worth buying is ice nobody else can claim --
a limited-edition heirloom with ten thousand years behind it, sold
on the embarrassment of drinking tap water like everyone else.
"""

import os

LINE = (
    "This isn't ice, it's a limited-edition Antarctic heirloom: "
    "one cube, ten thousand years in the making, and it makes "
    "every other penguin on this iceberg look like he's drinking "
    "tap water."
)


def main():
    # The gate refuses anything outside 1-199 characters or more than
    # one line, so fail loudly here instead of shipping a bad entry.
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars"
    assert "\n" not in text, "line must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
