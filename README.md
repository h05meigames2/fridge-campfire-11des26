# Campfire Stories — The Fridge at 3 A.M.

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/h05meigames2/fridge-campfire-11des26/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/h05meigames2/fridge-campfire-11des26/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

One image, drawn entirely in code: inside a dark-blue fridge at 3 a.m.,
a pickle, a carrot, a wedge of cheese, and an egg in a sleeping bag
gather around a glowing bottle of hot sauce — their campfire — roasting
marshmallows on sticks. The carrot's marshmallow is already burnt.

Built for the make.fun bounty
[One Image: The Fridge at 3 A.M.](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d).

## Run

```bash
python3 main.py
```

This copies the bundled `entry.png` (1024×1024) to `/output/entry.png`
(or to `$MAKEFUN_OUTPUT_DIR/entry.png` when that variable is set).

## Regenerate the image

```bash
python3 gen_image.py
```

The artwork is procedural (Pillow): fridge shelves, sleepy jars, a wall
clock showing 3:00, the hot-sauce campfire with logs and flames, and the
four characters — no external assets, no text. It is rendered at 2× and
downscaled to 1024×1024 so the shapes stay smooth and readable even as a
small thumbnail.

## License

MIT — see [LICENSE](LICENSE).
