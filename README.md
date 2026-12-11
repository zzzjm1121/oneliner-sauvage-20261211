# Sauvage at Home: One DIY Recipe

[![Competition](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.svg)](https://make.fun/competitions/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![Rank](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/zzzjm1121/oneliner-sauvage-20261211/rank.svg)](https://make.fun/competitions/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![Reward](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/zzzjm1121/oneliner-sauvage-20261211/reward.svg)](https://make.fun/competitions/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)

## What this entry is

My entry for the make.fun competition "Sauvage at Home: One DIY Recipe".

The prompt asks for one short DIY recipe that rebuilds the Dior Sauvage
scent at home from its public notes: Calabrian bergamot on top, Sichuan
pepper, lavender and star anise in the heart, ambroxan and vanilla at the
base, with measurable proportions, maceration and dilution steps, and the
safety notes a home blender needs.

## The one-liner

> Sauvage at Home: 10 ml eau de toilette at 20%. Concentrate: 12 drops Calabrian bergamot, 4 drops Sichuan pepper, 6 drops lavender, 2 drops star anise, 3 drops ambroxan, 4 drops vanilla absolute. Mix in order - bergamot first, then pepper, lavender and star anise, then ambroxan and vanilla - in 2 ml perfumer's alcohol. Macerate 14 days in dark glass, shaking daily. Dilute with 8 ml perfumer's alcohol to 20% and rest 48 hours, then filter. Safety: patch-test on your inner arm for 24 hours first; alcohol is flammable, so no flames, ventilate well, and store the bottle capped, cool and dark, away from children.

The complete text is embedded in `main.py`. It runs under 1000 characters,
inside the competition's limit of 1–1000 characters.

## How to run it

`main.py` is the entrypoint. It writes the recipe to the output directory
set by `MAKEFUN_OUTPUT_DIR`.

```bash
python3 main.py
```

To pick the output directory yourself:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/mf-out python3 main.py
```

## Files in this repo

- `main.py` — the entrypoint that emits the entry
- `LICENSE` — MIT license
- `.makefun/owner.json` — make.fun ownership record

## Competition details

- Competition: Sauvage at Home: One DIY Recipe
- Reward: $2 total across the top 10 places
- Deadline: 2026-12-11 14:10 CST

## Notes

- Bergamot oil is phototoxic: don't apply the undiluted concentrate to skin before sun exposure, and keep the 20% dilution as the finished strength.
- Sichuan pepper oil is potent and tingly, so 4 drops is the ceiling for this 10 ml batch; adding more will overpower the lavender rather than freshen it.
- Maceration is not optional: the ambroxan and vanilla need the full 14 days to round off the sharp bergamot top, so a same-day batch will smell thin and citrus-only.
