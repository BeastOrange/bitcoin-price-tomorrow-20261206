from pathlib import Path

ENTRY_TEXT = (
    "$43,800 tomorrow. A 17% liquidation flush to $40,833 already forced out "
    "leveraged longs; with Sunday books thin and no ETF flow to chase, short "
    "covering lifts BTC in a relief bounce, but shaken spot buyers cap it well "
    "below the breakdown."
)


OUTPUT_PATHS = (
    Path("/output/entry.txt"),
    Path("/tmp/entry.txt"),
    Path("./output/entry.txt"),
)


def write_entry(text: str, paths: tuple[Path, ...]) -> Path:
    """Write entry text to the first writable destination in paths."""
    last_error = None
    for path in paths:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            return path
        except OSError as exc:
            last_error = exc
    if last_error is not None:
        raise last_error
    raise ValueError("No output paths provided.")


def main() -> None:
    """Validate ENTRY_TEXT length and persist the entry using fallback paths."""
    if not 1 <= len(ENTRY_TEXT) <= 280:
        raise ValueError(f"ENTRY_TEXT length must be 1-280 chars, got {len(ENTRY_TEXT)}")
    write_entry(ENTRY_TEXT, OUTPUT_PATHS)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
