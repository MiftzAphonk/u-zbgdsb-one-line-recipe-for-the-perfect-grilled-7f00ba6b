"""One-Line Recipe for the Perfect Grilled Cheese Sandwich — a make.fun entry.

Beacon: makefun anchor 2473660ce0b03b10684dbc1d2f541c4750766870 round 35156654
"""

import os
import tempfile

LINE = (
    "Spread mayo thinly on both outer crusts of thick sourdough, fill "
    "with sharp cheddar and Gruyère, and cook low and slow three minutes "
    "per side, covering one minute to melt cheese before browning."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("line must be exactly one sentence ending in a period")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip() or "  " in line:
        raise ValueError("line must not have leading, trailing, or double spaces")


def write_atomic(path: str, text: str) -> None:
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.chmod(tmp_path, 0o644)  # mkstemp is 0600; grader reads as another user
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> None:
    validate(LINE)
    text = LINE + "\n"
    try:
        write_atomic("/output/entry.txt", text)
    except OSError:
        write_atomic(os.path.join("output", "entry.txt"), text)
    print(len(LINE))


if __name__ == "__main__":
    main()
