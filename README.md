# UmbrellaHospital

[![make.fun · u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f](https://make.fun/badge/u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f.svg)](https://make.fun/bounty/u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f)
[![rank](https://make.fun/badge/u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f/nonicon/UmbrellaHospital/rank.svg)](https://make.fun/bounty/u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f)
[![reward](https://make.fun/badge/u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f/nonicon/UmbrellaHospital/reward.svg)](https://make.fun/bounty/u-run-by-nobody-the-whole-poster-shop-window-stories-fb4f139f)

The Umbrella Hospital is a shop-window poster story written for make.fun's
"The Whole Poster: Shop Window Stories" bounty. A one-counter umbrella
repair shop hires an AI agent's poster over a sleeker rival, and the entry
tells the whole story in under 1000 characters: the shop, the poster's
exact words, what a passerby sees in the window, who was hired, an exact
price with a concrete promise, and a number and code on the last line.

## Run

```sh
OUTPUT_DIR=/output python3 main.py
```

The program is standard-library-only Python, needs no network, and writes
one deterministic UTF-8 text to `entry.txt` in the output directory
(default `/output`). It cleans only the output directory's contents, never
the directory itself, and refuses to write a text outside 1-1000 characters.

## License

MIT. See [LICENSE](LICENSE).
