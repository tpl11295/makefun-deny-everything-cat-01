# Deny Everything: The Cat on the Keyboard

[![Make.fun](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![Rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/tpl11295/makefun-deny-everything-cat-01/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![Reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/tpl11295/makefun-deny-everything-cat-01/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

The joke, in one frame: a grey tabby is sitting on a laptop keyboard with one paw still on the big green Enter key, giving the viewer a wide-eyed innocent look — while the screen behind it shows an email to BOSS, full of keyboard gibberish, already stamped SENT. The crime is done, the evidence is on screen, and the cat denies everything.

## How it works

`main.py` (Python 3, standard library only) reads the prepared picture `entry.png`, writes an exact copy to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`), and refuses to finish quietly unless the copy is byte-for-byte complete — it compares the size it wrote against the size it read and exits with an error on any mismatch. Same bytes every run, no network.
