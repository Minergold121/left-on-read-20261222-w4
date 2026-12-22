"""Write one excuse for leaving someone on read to /output/entry.txt."""

import os

ENTRY = (
    "Sorry, I read it, nodded at my phone like you could see me, "
    "said 'exactly' to an empty room, and my brain filed that as "
    "a completed conversation."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
