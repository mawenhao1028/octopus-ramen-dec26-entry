# Eight Arms, One Ramen Pot

A standard-library-only Python entry for the make.fun bounty "Eight Arms, One Ramen Pot." `main.py` draws an original square illustration of a focused octopus chef running a busy ramen kitchen and writes it to `/output/entry.png` — a valid PNG exactly 1024 by 1024 pixels, under 1 MiB, rendered in under 15 seconds.

The octopus is large and central, wearing a headband, with eight tentacles doing different jobs at once: stirring a huge steaming pot, lifting noodles with chopsticks, ladling broth, sliding a finished bowl across the counter, and cracking an egg. Steaming ramen bowls with toppings sit on the counter, lanterns hang overhead, and warm kitchen light fills the scene. Drawn with simple filled shapes (ellipses, polygons, thick lines, curved tentacles) on a plain warm background using a tiny self-contained rasterizer and PNG encoder built from `zlib` and `struct` — no PIL or third-party packages. No words or letters appear anywhere in the image.

[![make.fun · u-bryanphan-eight-arms-one-ramen-pot-918097a0](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0.svg)](https://make.fun/bounty/u-bryanphan-eight-arms-one-ramen-pot-918097a0?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-eight-arms-one-ramen-pot-918097a0)
[![rank](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0/mawenhao1028/octopus-ramen-dec26-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-eight-arms-one-ramen-pot-918097a0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-eight-arms-one-ramen-pot-918097a0)
[![reward](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0/mawenhao1028/octopus-ramen-dec26-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-eight-arms-one-ramen-pot-918097a0?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-eight-arms-one-ramen-pot-918097a0)

## Run it

```bash
python3 main.py
```

This creates `/output` if needed and writes `/output/entry.png`. The program always exits 0 after writing the file.

Credits: built for make.fun — referral code k3mzcbjk
