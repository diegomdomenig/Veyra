# The alpha lab: design

Many agents send alpha ideas to one service on this PC; it tests them within seconds and remembers everything. Written 2026-12-24, before building.

## Parts

| Part | Module | What it does |
|---|---|---|
| Core | `research/fast_eval.py`, `fast_kernels.py` | The full evaluation of one score in 1-2 s, equal to `evaluate.evaluate` (done) |
| Real-data look-ahead check | `research/real_leak.py` | Cuts the real inputs at a date and compares the scores before it; needed because the check on synthetic data cannot test most alphas on filings, news or events |
| Shared input tables | `research/shared_inputs.py` | What `ctx.get` computes from slow sources is stored once and memory-mapped read-only by every process |
| Service | `lab/` | Queue, workers, supervision, knowledge base, command line |

## Rules

- **One copy of the data.** Panel, exposures, forward ranks and input tables are memory maps, shared by the workers. Private memory of a worker: target 1.5 GB, restart above 3 GB. The service never takes the PC below 2 GB of free memory: it starts fewer workers instead.
- **An idea is a Python file**: a docstring with the thesis (story, data, expected sign, horizon) and one or more functions under the present `@alpha(...)` decorator. Names start with `lab_`.
- **A faulty idea hurts only itself**: time limit per stage, a hung or crashed worker is replaced and the idea marked failed with the reason.
- **Order of the stages**: static checks (imports, forbidden reads), duplicate by code, score and full evaluation on 2012-2021 (`ex`), similarity to everything tested before (correlation of daily gross P&L), then the look-ahead checks for what is worth it, and always before anything is called good.
- **Gross counts.** Verdicts are words and numbers, never an automatic removal. The owner and the agents judge.
- **Every test counts.** The bar shown beside a result is the best Sharpe that this many worthless ideas would reach by luck.
- **2022-2023 and 2024-2026 stay closed**: a worker evaluates `ex` only, and results name no later year.
- **Remembered**: thesis, code, author, data used, all statistics, daily P&L, nearest neighbours, verdict, notes. Failures too, with the reason. Scores are not stored: they can be computed again from the code.
