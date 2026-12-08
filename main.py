"""Write one vivid sentence about the best instant-noodle upgrade to entry.txt."""

import os

SENTENCE = (
    "Toast the dry noodle block in sesame oil until its edges turn golden, "
    "then simmer it in the broth so every strand carries a nutty, smoky "
    "depth no packet seasoning can fake."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
