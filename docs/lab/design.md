# The alpha lab: design

Many agents send alpha ideas to one service on this PC; it tests them within seconds and remembers everything. Written 2026-12-24, before building. Changed 2027-01-01: the window ends in 2023, and every idea belongs to one of two auctions ([open_close.md](open_close.md)); those of the closing auction decide at 15:45, for its orders must be in before 15:50, while the library stays at 15:30.

## Parts

| Part | Module | What it does |
|---|---|---|
| Core | `research/fast_eval.py`, `fast_kernels.py` | The full evaluation of one score in 1-3 s, equal to `evaluate.evaluate` |
| Opening auction | `research/opening.py` | Returns from open to open, the market at 09:25, and the engine for alphas that trade in the opening auction |
| What is known when | `research/timing.py`, `ctx.events` in `alphas/base.py` | Per table, from which decision on a row may be used in each kind; `timing.clock` has the two times |
| Fundamentals on time | `research/fund_ontime.py` | What `ctx.fund` gives an idea: a report counts from the first decision after EDGAR accepted it. Files of their own; the library's arrays stay as they were |
| Real-data look-ahead check | `research/real_leak.py` | Cuts the real inputs at a date, at the time of the decision, and compares the scores before it; needed because the check on synthetic data cannot test most alphas on filings, news or events. Of an alpha that reads tables of events it also leaves out those of every third session (`_late_rows`), which shows a use of `known` or a date of publication a day early on whatever day it happens |
| Shared input tables | `research/shared_inputs.py` | What `ctx.get` computes from slow sources is stored once and memory-mapped read-only by every process |
| Service | `lab/` | Queue, workers, supervision, knowledge base, command line |
| What trading adds | `lab/trading.py` | Halts, costs by the time of the trade, the prices at 09:35 and until 10:00 |
| Holdout run | `lab/holdout.py` | Chosen tests on 2024-2026, outside the service |

## Rules

- **One copy of the data.** Panel, exposures, forward ranks and input tables are memory maps, shared by the workers. A worker holds both auctions: the engine of the open is made when the first opening alpha comes, and shares the panel, the context and what the close one has (0.2 GB more). One worker for both is simpler than a service per kind, and an idea for both auctions reads its tables once. Private memory of a worker: 1.5 to 3 GB for the numbers (rarely 4), 2 to 5 GB while the look-ahead check on real data runs, restart above 3 GB. The service never takes the PC below 2 GB of free memory: it starts fewer workers instead. The first worker needs 5 GB free, each further one as much beside what the others may still take (about 6.5 GB free for the second). A look-ahead check begins only when the memory is there that the last checks of this idea or this author took (`Worker.fits`); after one ran out of memory there is a single worker for five minutes.
- **Live trading goes first.** `lab/hours.py` says when the lab rests: on trading days from 05:15 to 16:15 New York, and around the evening's jobs. No worker exists then. Supervisor and workers run below the normal priority.
- **The lab trades as one could** (`lab/trading.py`): no change of a position on a day without a bar, costs of a book of $1 million on the dollars of the auction and with the spread measured at that time of day, and beside the opening auction the same book at 09:35 and at the average price until 10:00. `evaluate` outside the lab stays as it was: it values a stock without a bar at its last close and lets the score change the position there.
- **An idea is a Python file**: a docstring with the thesis (story, data, expected sign, horizon) and one or more functions under the `@alpha(...)` decorator. Names start with `lab_`. `at="both"` makes two alphas of one function, `NAME` and `NAME__open`.
- **Each kind is one test.** The kind is part of the fingerprint (`@open` at its end) and a column of the store. One luck bar counts both, since whoever picks the best picks among all. Nearest alphas are looked for within a kind, because their daily P&L runs over other hours; the same idea at the other auction is named beside.
- **A faulty idea hurts only itself**: time limit per stage, a hung or crashed worker is replaced and the idea marked failed with the reason.
- **Order of the stages**: static checks (imports, forbidden reads), duplicate by code, score and full evaluation on 2012-2023 (`is`), similarity to everything tested before (correlation of daily gross P&L), then the look-ahead checks for what is above the luck bar, and always before anything is called good. The checks are work of their own behind the numbers of all jobs (`Store.claim`): they take minutes where the numbers take seconds, and five researchers waited for each other's.
- **Gross counts.** Verdicts are words and numbers, never an automatic removal. The owner and the agents judge.
- **Every test counts.** The bar shown beside a result is the best Sharpe that this many worthless ideas would reach by luck, 100 at least. Only facts are stored; the verdict is made when somebody asks, with the count of that moment.
- **2024-2026 stays closed**: a worker evaluates `is` only, whatever an idea reads ends with 2023-12-31, also what a loader of the library reads for it (a loader goes by the last session of the panel it is given, and an idea can make one with later dates), and the service refuses to start with the holdout open. Values that a table of before 2024 holds about later days (the end of a period, today's status) are emptied.
- **The holdout run is apart.** `veyra lab holdout` starts a process of its own on the data root with the later years, computes the stored code on both windows, and compares 2012-2023 with the lab's answer: when they differ, the tables do, and the new number is not to be trusted. What it finds goes into `lab_holdout/` and `docs/alpha_research/holdout_log.md`, never into the lab's store, so no agent meets it in a search.
- **Remembered**: thesis, code, author, auction, data used, all statistics, daily P&L, nearest neighbours, verdict, notes. Failures too, with the reason. Scores are not stored: they can be computed again from the code.
