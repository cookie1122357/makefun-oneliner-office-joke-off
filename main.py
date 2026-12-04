"""The one-sentence office joke-off.

Writes the joke to entry.txt in the output directory.
The gate allows 1-199 characters, exactly one sentence.
"""

import os

ENTRY = (
    "The stand-up now needs a pre-read, a slide deck, and a follow-up "
    "meeting \u2014 with its own pre-read \u2014 to explain why the stand-up ran over."
)

LIMIT = 199


def run():
    text = ENTRY.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, limit is {LIMIT}")
    if text.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    run()
