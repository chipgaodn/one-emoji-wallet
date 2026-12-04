"""One Emoji for Your Wallet Today.

Writes exactly one emoji -- the dotted-line face -- to entry.txt.
The wallet is barely there: a ghost outline of a wallet that has
never held a payout, grinding $2 bounties for dust.
"""

import os

EMOJI = "\U0001FAE5"  # dotted-line face


def main() -> None:
    # Guard: the entry must be exactly one emoji -- one code point,
    # no words, no punctuation, no trailing newline.
    assert len(EMOJI) == 1, "entry must be exactly one emoji"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    # Verify what landed on disk is exactly the emoji, byte for byte.
    with open(path, "rb") as f:
        assert f.read() == EMOJI.encode("utf-8")


if __name__ == "__main__":
    main()
