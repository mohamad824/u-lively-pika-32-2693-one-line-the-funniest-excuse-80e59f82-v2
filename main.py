"""One-line sick-day excuse, delivered to /output/entry.txt."""

import os

EXCUSE = (
    "Can't come in: I sneezed so hard my smartwatch called emergency "
    "services, and now I have to spend my sick day convincing a very "
    "concerned robot that I'm alive."
)


def main():
    assert len(EXCUSE) <= 160, len(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
