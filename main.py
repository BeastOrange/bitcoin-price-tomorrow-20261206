from pathlib import Path

ENTRY_TEXT = (
    "$43,800 tomorrow. A 17% liquidation flush to $40,833 already forced out "
    "leveraged longs; with Sunday books thin and no ETF flow to chase, short "
    "covering lifts BTC in a relief bounce, but shaken spot buyers cap it well "
    "below the breakdown."
)


def main() -> None:
    """Write the BTC tomorrow price entry to the first writable output path."""
    candidates = (
        Path("/output/entry.txt"),
        Path("/tmp/entry.txt"),
        Path("./output/entry.txt"),
    )
    last_error = None
    for path in candidates:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(ENTRY_TEXT, encoding="utf-8")
            print(ENTRY_TEXT)
            return
        except OSError as exc:
            last_error = exc
    if last_error is not None:
        raise last_error


if __name__ == "__main__":
    main()
