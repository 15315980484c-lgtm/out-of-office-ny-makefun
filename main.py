"""Write one funny New Year's Day out-of-office reply."""

from pathlib import Path

ENTRY = (
    "I am out for New Year's Day, losing a fight to a champagne cork, "
    "a confetti cannon, and my resolution to check email, which died at 12:03."
)


def write_entry(targets=None):
    """Write ENTRY to each target, never crashing on a missing/unwritable path."""
    if targets is None:
        targets = [
            Path("/output/entry.txt"),
            Path(__file__).resolve().with_name("entry.txt"),
        ]
    written = []
    for target in targets:
        try:
            target = Path(target)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY + "\n", encoding="utf-8")
            written.append(target)
        except Exception:
            # /output may not exist locally, and the local copy is best-effort.
            continue
    return written


def main():
    write_entry()


if __name__ == "__main__":
    main()
