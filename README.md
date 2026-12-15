# Deny Everything — The Golden Retriever & The Sofa

[![make.fun · u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/ghalydongdong/deny-everything-retriever/rank.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/ghalydongdong/deny-everything-retriever/reward.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)

Built for the [make.fun Deny Everything bounty](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f).

An original editorial cartoon, drawn entirely in code with PIL (`render.py`, rendered
to the bundled `entry.png`; `main.py` is standard-library only and writes it to
`/output/entry.png`): a golden retriever sitting
proudly in the exploded remains of a sofa cushion — burst seam, fabric flaps peeled back,
white fluff drifting everywhere (including on his head) — wearing a calm, half-lidded,
sideways-glancing expression of total innocence:

> “I have never seen this cushion before.”

## Run

```bash
python3 main.py            # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # local check
```

Output: `entry.png`, 1024×1024, well under 1 MiB. Bold shapes and a centred composition
keep the joke readable at thumbnail size. Rendered at 2× and downscaled for clean edges.

## License

MIT — see `LICENSE`.
