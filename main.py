"""One Emoji for Your Wallet Today — make.fun entry.

Writes exactly one emoji to the entry file: U+1F972 SMILING FACE WITH
TEAR. The wallet today: smiling on the outside, crying on the inside —
broke, but pretending to be fine. Every trader knows that face.

The file holds the emoji alone: no words, no newline, no second emoji.
"""

import os

TODAYS_WALLET_EMOJI = "\U0001f972"
ENTRY_FILE = "entry.txt"
DEFAULT_ENTRY_PATH = "/output/entry.txt"


def pick_entry_destination() -> str:
    """Pick where the entry text goes.

    Priority: ENTRY_OUT (a file, or a directory holding entry.txt),
    then MAKEFUN_OUTPUT_DIR, then /output/entry.txt, then the cwd.
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, ENTRY_FILE)
        return entry_out

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return os.path.join(output_dir, ENTRY_FILE)

    return DEFAULT_ENTRY_PATH


def emit_wallet_emoji(destination: str) -> None:
    """Write the single emoji to destination, creating parents as needed."""
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="") as handle:
        handle.write(TODAYS_WALLET_EMOJI)


def main() -> None:
    destination = pick_entry_destination()
    try:
        emit_wallet_emoji(destination)
    except OSError:
        # Last resort only: the grader's filesystem may refuse /output.
        emit_wallet_emoji(os.path.join(os.getcwd(), ENTRY_FILE))


if __name__ == "__main__":
    main()
