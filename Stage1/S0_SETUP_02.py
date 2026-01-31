"""Task: S0_SETUP_02 — confirm folder layout."""

from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    stages = sorted(p.name for p in root.iterdir() if p.is_dir())
    print("Detected stages:", ", ".join(stages))


if __name__ == "__main__":
    main()
