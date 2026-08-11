# Kaggriculture Competition Agent

A Kaggriculture competition agent built around a deterministic action trajectory with a small state-aware correction layer.

## Repository structure

- `main.py` — Kaggle submission agent.
- `build_submission.py` — compiles, smoke-tests, and packages `main.py` into `submission.tar.gz`.
- `notebooks/strict_future_v25_meta_reset.ipynb` — experiment notes and validation summary.
- `.gitignore` — excludes generated archives, local data, credentials, caches, and editor files.

## Strategy overview

The agent uses a fixed replay-derived action backbone and applies limited runtime corrections:

- actor-local recovery when an unexpected `WEED` blocks a planned `PLANT` or `BUILD_PASTURE`;
- ordering of route-existing `SELL` actions using estimated nonlinear market price impact;
- bounded Town-demand weighting when ranking those existing sell slots;
- hand-action alignment and a safe `PASS` fallback if an unexpected exception occurs.

The controller deliberately does **not** create, delete, or resize ordinary `SELL` orders.

## Provenance note

The fixed action backbone was reconstructed from publicly observable competition replay behavior. This repository does not claim that underlying trajectory as an independently invented production schedule. The controller logic, validation work, packaging, and later modifications should be evaluated separately from the replay-derived backbone.

No opponent name, team identifier, submission identifier, or episode identifier is used by the runtime agent.

## Build the Kaggle submission

```bash
python build_submission.py
```

This creates:

```text
submission.tar.gz
└── main.py
```

The archive is generated locally and intentionally ignored by Git.

## Development notebook

The notebook contains historical experiment results and discussion. Those results are local counterfactual/replay evaluations and should not be interpreted as a guaranteed public leaderboard score.

## Requirements

`main.py` uses only the Python standard library.

The notebook additionally uses:

- pandas
- matplotlib

Install notebook dependencies if needed:

```bash
python -m pip install pandas matplotlib
```
