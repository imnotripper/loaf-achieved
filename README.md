[![make.fun · u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/imnotripper/loaf-achieved/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/imnotripper/loaf-achieved/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

# Loaf Achieved

![Loaf Achieved](entry.png)

A tiny round kitchen robot — cream apron, flour-dusted face, one big glowing
amber eye squinting with pride — hoists its first sourdough overhead. The loaf
is huge, lopsided, leaning hard left, scored crust and all, with one flour
handprint pressed into it. It does not care that the loaf is winning. Loaf
achieved.

Entry for the make.fun bounty
[Loaf Achieved](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7).

## How it is made

`main.py` draws the whole scene procedurally with Pillow: layered gradients
and blurred ellipses for the warm peach kitchen and flour clouds, irregular
blob shapes for the crust, a rotated loaf layer for the lean, and 2x
supersampling downscaled to a clean 1024x1024 PNG (well under 1 MiB).

Run it:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

Face and loaf together occupy well over 60% of the frame height, and the
background stays to a handful of quiet elements — a shelf of jars, a ladle, a
whisk, the counter and board — so the joke reads at thumbnail size.
