"""Best Excuse Wins -- one-line excuse writer.

Writes a single sentence, the funniest excuse for missing a deadline,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only, no network, deterministic: the same line on
every run.
"""

import os

EXCUSE = (
    "My laptop auto-updated at 2am, rebooted mid-sentence, "
    "and emailed you a blank file with the subject line already apologising."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
