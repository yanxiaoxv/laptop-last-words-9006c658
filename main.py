"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when that variable is set and non-empty): the last words of a laptop
at 1% battery with a flickering screen, in English, 1-120 characters,
landing on a cold read with no setup and no explanation.

Draft 1 leaned on the update-dialogue gag. It is funny, but the
"Remind me later" beat is a stock software joke that any program
could tell; the judge brief rewards a distinct laptop voice and
freshness over charger / save-your-work / light-at-the-end lines,
so draft 2 (below, the shipped line) moves the joke onto the one
thing only a laptop can bequeath: its open tabs.
"""

import os

LINE = (
    "At 1%, screen flickering: tell my 47 open tabs I loved them "
    "— except the one playing music since Tuesday."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what actually landed on disk: a short write or a bad
    # encoding must fail loudly here, not at judging time.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the intended line"
    assert "\n" not in written, "entry.txt must be a single line"
    assert 1 <= len(written) <= 120, len(written)
    assert written.strip(), "entry.txt is blank"
    # The dying-laptop signals and the closing beat are the joke:
    # guard them so a later edit cannot quietly flatten the line.
    assert written.startswith("At 1%, screen flickering:"), "opening changed"
    assert written.endswith("playing music since Tuesday."), "closing beat changed"


if __name__ == "__main__":
    main()
