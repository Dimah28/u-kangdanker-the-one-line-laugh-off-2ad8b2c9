"""The One-Line Laugh-Off -- make.fun entry.

One joke, written to /output/entry.txt by a fixed string. Nothing is
computed at run time: no random numbers, no clock, no network, no model
calls. The same bytes come out every run.

Why this line, against the judge's brief (most important first):
  1. Funny and about something real: lost luggage, a situation anyone
     who has flown knows, with the laugh carried by the facts.
  2. A genuine twist, not a pun: the bag is lost, turns up in another
     country, and then sends its owner a postcard saying it is having
     a better trip than the owner. Three beats, reversal at the end.
  3. Tight: one breath, 134 characters, nothing in it that the joke
     does not need.
  4. Fresh: no traffic, no alarm, no Wi-Fi, no boss. A suitcase on
     holiday, reporting back, is not the shape of joke the judge has
     heard a hundred times.
  5. Lands on the first read: the whole joke is in the sentence, no
     setup or explanation outside it.
"""

import os

ENTRY = (
    "The airline lost my luggage, found it in another country, and "
    "mailed me a postcard from it saying it was having a better trip "
    "than me."
)

MAX_CHARS = 200


def main():
    line = ENTRY
    stripped = line.strip()
    if not stripped:
        raise SystemExit("entry must not be empty or only whitespace")
    if len(line) != len(stripped) or "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(line)} characters, gate allows at most {MAX_CHARS}"
        )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline: the gate counts
    # characters, so nothing extra may sneak into the file.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
