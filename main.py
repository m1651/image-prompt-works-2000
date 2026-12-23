"""Write a reusable two-line image prompt to /output/entry.txt."""

import os

# Eye-level framing, an off-centre subject and low sun from the left
# transfer to people, animals, objects and places alike; the low sun is
# what forces the one named detail, a long shadow toward the camera.
PROMPT = (
    "35mm photo, [subject] eye-level, off-centre, low sun from left, "
    "plain backdrop, long shadow toward camera"
)
DETAIL = "long shadow toward camera"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(f"{PROMPT}\n{DETAIL}")


if __name__ == "__main__":
    main()
