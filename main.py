"""Write one late excuse to $ENTRY_OUTPUT_DIR/entry.txt (default /output)."""
import os

LINE = (
    "Sorry, 15 min late - held my neighbour's ladder for 'two seconds' and she's "
    "still up there reading a 1998 postcard from the gutter. Aloud."
)


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR") or "/output"
    assert len(LINE) <= 140
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
