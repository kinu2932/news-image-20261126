# The World in One Day — Thursday 26 November 2026

A broadsheet front page summing up the world's news of Thursday
26 November 2026 in one 1024×1024 image. Entry for the make.fun
competition `news-image-20261126` ($100, 50 places).

## The image

- **40 stories, 10 regions, 18 fields, 17 sources** — every story
  happened, or was first reported, on Thursday 26 November 2026.
- **Lead story:** Macy's 100th Thanksgiving parade postponed to
  Saturday — a nor'easter brings 60 mph gusts to New York, the first
  weather delay in the parade's 100 years (Reuters / WSJ / CNN).
- Also: EU leaders meet on the €1.58tn budget and a €45bn Ukraine
  loan; India marks 18 years since the 26/11 Mumbai attacks and
  77 years of its Constitution; Gukesh–Sindarov Game 3 ends in a
  60-move draw, 1.5–1.5.
- World map with pins 1–10, a UTC timeline, a markets bar chart
  (KOSPI +1.2%, Nikkei +1.4%, Euro Stoxx +1.9%), and a date check
  listing older news that is *not* 26 November.

## How it was built

- `compose.py` — the composition, built locally with PIL
  (Liberation Serif/Sans). Layout, map, timeline, charts and the
  small drawn scenes are all PIL; the hero art and the India scene
  are Flux images (Pollinations, fixed seeds 26001 / 26002).
- `hero-flux.png` / `scene-india-flux.png` — the two Flux artworks
  used by `compose.py`.
- `entry.png` — the composed 1024×1024 front page.
- `main.py` — the entry program (stdlib only): it copies
  `entry.png` to `/output/entry.png`, so the grader run is
  byte-identical every time.

Run `python3 compose.py` to re-compose `entry.png`, then
`MAKEFUN_OUTPUT_DIR=out python3 main.py` to test the copier.

## License

MIT — see `LICENSE`.
