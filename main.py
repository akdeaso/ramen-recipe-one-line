"""Entry for 'One-Line Recipe for the Perfect Bowl of Ramen'.

Writes one cookable ramen recipe line to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt, per the bounty rules). The trick:
kimchi is charred in pork fat until its sourness caramelizes sweet
before the stock goes in, and its juice — usually thrown away — is
the tare. Standard library only.
"""

import os
import sys

ENTRY = (
    "Char 100g kimchi in pork fat till sour turns sweet, add 400ml "
    "chicken stock, 2 tbsp kimchi juice, 1 tsp soy, cook wavy noodles "
    "2 min, top pork belly, 6½-min egg, scallions, sesame oil, tofu puffs."
)

MAX_CHARS = 200


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    # Audit pass: the brief demands one sentence, so the line must end
    # with its only full stop (196 chars as written, inside the gate).
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be a single sentence")
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
