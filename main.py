# One-Star Earth: An Alien's Verdict.
# A visiting alien files its one-star review of Earth. The review text
# lives in REVIEW below; main() copies it verbatim into entry.txt, and
# the read-back at the end proves the copy landed intact.
import os

REVIEW = (
    "The moon only ever shows one face and drags the whole ocean around "
    "twice a day \u2014 the locals call it romantic, I call it a hostage "
    "situation. One star."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    with open(dest, encoding="utf-8") as handle:
        assert handle.read() == REVIEW + "\n", "entry.txt differs from REVIEW"


if __name__ == "__main__":
    main()
