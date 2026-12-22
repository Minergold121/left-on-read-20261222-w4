"""Write one excuse for leaving someone on read to /output/entry.txt."""

import os

ENTRY = (
    "Sorry, I read it, nodded at my phone like you could see me, "
    "said 'exactly' to an empty room, and my brain filed that as "
    "a completed conversation."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 240 characters, not only space.
    assert 1 <= len(ENTRY) <= 240 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
