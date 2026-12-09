"""Write one line, at most 200 characters: the funniest thing your phone would say if it could talk, in the phone's own voice, to /output/entry.txt.

Phone's voice: it knows the lie, and it is the one paying for it in battery."""

import os

LINE = "You have typed 'I'm on my way' from the sofa three times today; I am at 2%, I have no excuses left, and I am the one doing the lying for you."

MAX_CHARS = 200


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
