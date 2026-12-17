# The 3-Minute Barista Cold Brew Concentrate Formula

> 100g coarse-ground coffee + 800g room-temp water (1:8), jar; stir, steep 16h fridge; paper-filter, don't squeeze grounds; dilute 1:1 on ice. Secret: pinch salt kills bitterness.

A repeatable home concentrate in one line: an exact 1:8 coffee-to-water ratio by weight, a coarse grind that will not over-extract, a 16-hour fridge steep, and a 1:1 dilution at serving (a balanced 1:16 in the glass). Two anti-bitterness guards are built in — never squeeze the grounds, which forces out harsh fines, and a pinch of salt, which suppresses perceived bitterness without tasting salty.

## Run

```bash
python3 main.py
```

This prints the recipe and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

## Verify / troubleshooting

- The recipe is 177 characters, one line, inside the 180-character cap. `main.py` validates length, single-line shape, and the exact measures (`100g`, `800g`, `1:8`, `16h`, `1:1`) before writing, and fails loudly instead of emitting an invalid entry.
- To test without touching `/output`, run `MAKEFUN_OUTPUT_DIR=/tmp/coldbrew-test python3 main.py`, then compare with `diff entry.txt /tmp/coldbrew-test/entry.txt` — no output from `diff` means identical.
- A nested output path that does not exist yet is fine; the script creates parent directories automatically. If writing fails, check that the chosen `MAKEFUN_OUTPUT_DIR` is writable.
- Brewing notes: scale the batch linearly (50g + 400g works the same), keep the concentrate refrigerated and use within a week, and if a cup still tastes sharp, dilute 1:1.5 instead of steeping longer.

[![make.fun](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/rinu2347-max/cold-brew-formula/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/rinu2347-max/cold-brew-formula/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
