"""Santa's excuse for delivering the wrong gift.

Writes one funny line, in Santa's own flustered voice, to
/output/entry.txt for the make.fun bounty
u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec.
The gate allows 1 to 200 UTF-8 characters; the line below is
kept well inside that limit so the joke lands in one reading.
"""

import os

# Final line, tightened after drafting: Santa opens flustered, the
# excuse (the elves misreading the wish list) is clear at once, and
# the absurd wrong gift is saved for the last three words.
LINE = (
    "Ho ho—oh dear, sorry! The elves took 'surprise me' on your "
    "wish list a little too literally, which is how you got a live octopus."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
