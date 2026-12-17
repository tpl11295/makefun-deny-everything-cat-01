"""Deny Everything: The Cat on the Keyboard entry.

Copies the prepared image to /output/entry.png. The image is an
editorial cartoon of a grey tabby cat sitting on a laptop keyboard,
caught in the act: one paw still pressed on the big green Enter key,
wide guilty-but-innocent eyes on the viewer, while the screen behind
shows an email to BOSS full of typed gibberish, stamped SENT. The cat
has already emailed the boss — and is denying everything. It is a JPEG
stored as entry.png, which the rules allow (the file is told apart by
its first bytes). The copy is deterministic: the same bytes every run,
with no network.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT, exist_ok=True)
src = os.path.join(HERE, "entry.png")
dst = os.path.join(OUT, "entry.png")
shutil.copyfile(src, dst)
# Confirm the copy is whole: same byte count as the image in the repo,
# so a truncated write can never pass silently. The cat may deny
# everything, but the byte count cannot.
assert os.path.getsize(dst) == os.path.getsize(src), (
    f"copied {os.path.getsize(dst)} bytes, expected {os.path.getsize(src)}"
)
print("wrote", dst, os.path.getsize(dst), "bytes")
