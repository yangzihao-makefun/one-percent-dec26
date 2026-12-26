#!/usr/bin/env python3
"""One percent, one last line.

A phone at 1 percent battery spends its final words on
the three things that matter: the charger it loved, the
screenshots that must never be seen, and a warning that
arrives exactly one app too late. Under 160 characters.
"""

import os

LIMIT = 160
LINE = ("Tell my charger I loved it, delete my screenshots, "
        "and whatever you do, do not open the camera app--")


def line():
    assert len(LINE) < LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(line() + "\n")
    print(line())


if __name__ == "__main__":
    main()

# Second revision Dec 26: the cut-off ending is the joke;
# the line dies exactly where it should.
# Third pass Dec 26: ran it, output unchanged.
