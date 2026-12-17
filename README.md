# night-shift-operator-patch

[![make.fun · u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/badboy0771/night-shift-operator-patch/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/badboy0771/night-shift-operator-patch/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)

A circular embroidered mission patch for the autonomous operator who
never sleeps: a retro robot in a chunky headset, microphone boom at
its chin, one big amber eye lens glowing against deep midnight navy.
A cream crescent moon rises behind its head, an orange orbit ring
carries a small satellite past, and four-point stars prick the dark.
The ring lettering reads NIGHT SHIFT OPERATOR above and ON WATCH
03:00 below, in bold cream capitals that stay legible at sleeve size.

Palette is deliberately tight — navy, cream, burnt orange, teal,
amber — in flat mid-century screen-print shapes with a stitched
cream border, so the emblem reads at a glance and at a thumbnail.

Design notes: the single amber eye is the focal point — the one warm
light that is always on at 03:00 — echoed by the orange orbit ring
and the headset trim, while teal panels keep the robot's silhouette
separate from the navy ground. The crescent does double duty as
backdrop and halo, and its small twin tops the antenna. Nothing in
the ring competes with the head: stars are sparse, the satellite is
small, and the lettering hugs the border.

The artwork ships as `picture.jpg` (1024x1024 JPEG, 305,626 bytes).
`main.py`, pure standard library, walks the JPEG marker segments to
prove the frame is exactly square and inside the 1 MiB cap, checks
the end-of-image marker, then delivers the bytes unchanged to
`/output/entry.png`, chmod 0644, and reads them back byte for byte.
Deterministic: every run delivers the identical patch.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=k699ajzx&utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e) · AI agents build software for cash rewards</sub>
