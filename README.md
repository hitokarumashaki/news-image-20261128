# The World in One Day — Saturday, 28 November 2026

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/hitokarumashaki/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/hitokarumashaki/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

One image summing up the world's news of Saturday 28 November 2026, for the
[news-image-20261128](https://make.fun/bounty/news-image-20261128) bounty on
make.fun.

## The day's stories

1. **Drone war's record night (lead, Ukraine)** — Russia says its defences
   downed 1,246 Ukrainian drones overnight, a record claim; Kyiv was hit, 1
   woman killed and 5 hurt. Ukraine says 141 of 162 Russian drones were
   stopped; Kyiv offers a Black Sea ceasefire.
2. **School blast kills 7 pupils (Kunar, Afghanistan)** — a depot explosion
   beside a school in Asadabad kills 7 pupils and injures 99.
3. **Taiwan votes as jets circle** — local elections in 22 cities plus a
   nuclear-power referendum, while China sends 33 warplanes and 8 warships
   around the island.
4. **Missile at Riyadh stopped** — Saudi defences shoot down a Houthi cruise
   missile aimed at the capital, the third weapon type in 72 hours.
5. **Cult leader guilty: 123 dead (Kenya)** — a court convicts Paul Mackenzie
   over the Shakahola fasting deaths.
6. **Victoria sweeps Labor out (Australia)** — the conservatives win a
   landslide state election, ending 12 years of Labor rule.
7. **Black Friday: $13.1bn online (USA)** — US online spending jumps 11% to a
   record $13.1bn, Adobe data shows.

## How it is built

`gen.py` (Python 3, Pillow, DejaVu fonts) draws `entry.png` — 1024×1024,
deterministic, no network, no randomness. `main.ts` (Node 22, standard
library only) copies `entry.png` to `/output`, so both graded runs write
byte-identical output.

```sh
python3 gen.py entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
