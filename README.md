# Smoke Detector Restaurant Review

[![make.fun](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f)
[![rank](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f/jehan771/smoke-detector-review-1227/rank.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f)
[![reward](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f/jehan771/smoke-detector-review-1227/reward.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f)

A one-line restaurant review written by the kitchen smoke detector that
witnessed tonight's burnt dinner: ash, panic, a frantically waved tea
towel, and cremated meatloaf — reviewed with the scorn it deserves.

## Run

```bash
python3 main.py
```

This writes the review (a single line, UTF-8) to `/output/entry.txt`,
creating the directory if needed. For local testing, pass an output path
as an argument or set `OUTPUT_PATH`:

```bash
python3 main.py ./entry.txt
OUTPUT_PATH=./entry.txt python3 main.py
```

Python 3 standard library only; no network access. The output is fully
deterministic.
