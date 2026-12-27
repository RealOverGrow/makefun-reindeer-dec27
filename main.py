# Authored for the backup-reindeer naming entry: Loiter waits.
import os

ENTRY = (
    "Meet Loiter: harnessed by 6 p.m. for 43 Christmases, called once "
    "in 1987, stood down in 9 minutes; he now leaves a note: wake me "
    "when Donner dies."
)


def main():
    # Gate: /output/entry.txt is UTF-8 text of 1 to 160 characters.
    # Assert at gate-5 margin (<=155), ASCII only.
    assert 1 <= len(ENTRY) <= 155
    assert ENTRY.strip()
    ENTRY.encode("ascii")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
