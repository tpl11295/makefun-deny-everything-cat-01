"""Deny Everything: The Cat on the Keyboard.

The program ships one picture: a grey tabby perched on a laptop
keyboard, one paw still on the big green Enter key, staring at the
viewer with wide guilty-innocent eyes while the screen behind it
shows an email addressed to BOSS, full of keyboard gibberish and
stamped SENT. The cat has already sent the email. The cat denies
everything.

The picture lives in the repository as entry.png (JPEG bytes under
a .png name, which the gate accepts). Running this program places
an exact copy at the output path the harness reads and then proves
the copy is complete by comparing sizes.
"""

from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"


def place_picture() -> Path:
    """Copy entry.png to the harness output directory and verify it."""
    import os

    if not SOURCE.is_file():
        raise SystemExit(f"missing source picture: {SOURCE}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    data = SOURCE.read_bytes()
    target.write_bytes(data)
    copied = target.stat().st_size
    if copied != len(data):
        raise SystemExit(
            f"short copy: wrote {copied} of {len(data)} bytes to {target}"
        )
    return target


if __name__ == "__main__":
    placed = place_picture()
    print(f"wrote {placed} {placed.stat().st_size} bytes")
