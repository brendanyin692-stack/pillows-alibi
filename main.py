from pathlib import Path

LINE = "I'm memory foam, Your Honor—my 3D mold proves you burrowed deeper after four alarms, which the law calls premeditated napping."

def main() -> None:
    """Write the pillow's alibi line to /output/entry.txt and print it."""
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f"{LINE}\n", encoding="utf-8")
    print(LINE)

if __name__ == "__main__":
    main()
