# Smoky Miso-Charred Fried Rice

[![make.fun · u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
[![rank](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/Djebrix/fried-rice-recipe/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
[![reward](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/Djebrix/fried-rice-recipe/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)

Entry for [The Seriously Upgraded Fried Rice Recipe](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e) on make.fun.

## What it is

`main.py` (Python 3, stdlib only) writes one complete fried rice recipe to
`/output/entry.txt` (or `$ENTRY_OUTPUT_DIR/entry.txt`). The recipe turns a
plain bowl of cold day-old rice into smoky miso-charred fried rice: exact
amounts for the sauce, protein, vegetables, egg and aromatics, five timed
steps with heat levels, two variation ideas, and three tips that keep the
grains separate, smoky and never soggy.

The upgrade: white miso whisked into the sauce, plus spring onions charred
black at the edges — caramelised and smoky, not just salty.

## Run

```sh
python3 main.py
```

Deterministic: two runs produce byte-identical output. The program asserts
the recipe is 1–1000 characters and contains every required section
(SAUCE, PROTEIN, VEG, EGG, AROMATICS, VARIATIONS, TIPS) on every run.

## License

MIT — see [LICENSE](LICENSE).
