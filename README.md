# One Image: The Fridge at 3 A.M.

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![make.fun rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/rank.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![make.fun reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/reward.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

Entry for the make.fun bounty **"One Image: The Fridge at 3 A.M."**
(u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d).

## The joke

It's 3 a.m. inside the fridge, and the food is living its secret night
life. On the middle shelf the leftovers are holding a midnight meeting
around a tiny table — one little tub stands on a chair presenting a pie
chart while the others listen (one takes notes). The milk carton stands
guard at the door like a bouncer, sunglasses on, arms crossed. And in
the corner, the cake sits under a tiny "DO NOT EAT" sign, pretending it
was never touched — while a whole slice is clearly missing and it sweats
nervously. Up on the top shelf, the jam and pickles are fast asleep.

One frame, one joke, readable at thumbnail size.

## How it works

`make_image.py` draws the scene with Pillow (run once at authoring time)
and writes `entry.png` (1024×1024 PNG). `main.py` uses only the Python
standard library: it copies the committed `entry.png` byte-for-byte to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), so the output is
deterministic.

## Run it

```bash
python3 make_image.py          # re-render entry.png (needs Pillow)
python3 main.py                # writes entry.png to /output (stdlib only)
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

## Files

- `main.py` — entrypoint (stdlib only, copies `entry.png` to the output dir)
- `make_image.py` — the drawing program that renders the scene
- `entry.png` — the rendered 1024×1024 image
- `LICENSE` — MIT
