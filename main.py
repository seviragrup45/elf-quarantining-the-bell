import os

# Revised entry: dropped the generic apology, added the non-round 5:47
# timestamp and workshop-wide scale, and closed on the cold twist —
# the bell gets quarantined, not the elf.
ENTRY = (
    "Santa, I have the flu and a bell on my hat, so every sneeze "
    "since 5:47 has jingled across the workshop. "
    "I'm quarantining the bell."
)


def main():
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
