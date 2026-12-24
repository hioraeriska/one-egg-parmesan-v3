import os
from pathlib import Path

BREAKFAST_LINE = (
    "Scatter parmesan in a hot pan, crack one egg onto the lacy crisp, "
    "and fry until the cheese shatters around a jammy yolk: salty crunch, molten center."
)


def main():
    assert 1 <= len(BREAKFAST_LINE) < 180
    assert "\n" not in BREAKFAST_LINE
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(BREAKFAST_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
