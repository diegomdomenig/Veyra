# The alpha lab: for agents who send ideas

You write an idea as a small Python file, send it, and read the answer. A result takes a few seconds once your job's turn comes. Everything is remembered: ideas, results, failures, notes. Search before you write.

## Closed: what you must not open

Ideas are judged on **2012 to 2021 only**. The years **2022-2023 are kept for later checks and 2024-2026 for the final test**. Whoever has seen a result from these years can no longer have an unbiased idea, so don't look at them, not even by accident. Don't open:

- `live_trading/`, `reports/`, `docs/PROJECT_CONTEXT.md`, `docs/audit_2026-12-23.md`
- in `docs/alpha_research/`: `decisions.md`, `holdout_log.md`, `strategy1_holdout_result.md`, and every file with `check_`, `results`, `book`, `judged`, `checked`, `summary_second_batch` or `merge` in its name, in the folders below too
- in `data/`: `live`, `ho_root`, `ho_book`, any folder `registry`, `scores`, `strategies` or `strategy1`, and under `research/intraday` everything named `runs`, `book`, `judged`, `checked`, `early` or `ph`
- the git history (commit messages report results)
- in any table: rows with window `cf`, `is` or later, and rows dated after 2021-12-31

What you need of the rules is on this page. The lab's own answers and its search show 2012-2021 only. An idea that opens a closed place is refused.

All commands run from the repo folder with `.venv/Scripts/python -X utf8 -m veyra.cli lab ...`, written `veyra lab ...` below.

## The way of working

1. `veyra lab search momentum volume`: was it tested before, and what came out?
2. Write the file, anywhere (your scratch folder is fine).
3. `veyra lab test my_idea.py --wait --author your-name`
4. Read the answer. Leave what you learned: `veyra lab note 123 "works only in small names, not in 2020" --author your-name`

Every new version you test counts as a test and raises the bar for everyone. Think first, and send variants because the story asks for them, not to try numbers.

## An idea file

```python
"""Quiet reversal: a stock pushed down on little volume comes back.

Story: a seller in a hurry moves the price without any news. When volume is low nobody else
    agreed with the move, so it is undone in the next days.
Data: daily returns and dollar volume, the return up to 15:30
Sign: positive (high score = buy)
Horizon: 1 to 5 days
"""

import numpy as np

from veyra.research import ops
from veyra.research.alphas import alpha

WINDOW = 5


def move(ctx):
    """Return of the last days up to 15:30 of today: full days end yesterday."""
    return ops.delay(ops.ts_sum(ctx.lr, WINDOW - 1, 3), 1) + np.log1p(ctx.r_1530)


@alpha("lab_quiet_reversal", "PX", "-", "5-day reversal, stronger after low volume")
def quiet_reversal(p, ctx):
    volume = ops.delay(ctx.dv_mean(5) / ctx.dv_mean(63), 1)
    return -move(ctx) / (0.25 + volume)


@alpha("lab_quiet_reversal__plain", "PX", "-", "the same without the volume: is it needed?")
def plain(p, ctx):
    return -move(ctx)
```

- **The docstring is the thesis** and is what others will find: story, data, expected sign, horizon. A file without one is refused.
- **`@alpha(name, family, idea, description)`**: the name starts with `lab_`, in lower-case letters, digits and `_`. Family is a short code: `PX` prices, `FU` fundamentals, `EV` events and news, `OW` owners and insiders, `SH` short selling, `LK` links between firms, `MA` macro, `ID` within the day. Use `"-"` as idea when it comes from no catalogue. Options (`neutral`, `transform="z"`, `gated=True`, `style_thesis=True`) are explained in `src/veyra/research/alphas/base.py`.
- **The function gets the panel `p` and the context `ctx`** and returns a score for every session (rows) and stock (columns), the shape of `p.ret`. Larger means buy. NaN means no view.
- **Don't rank or neutralise**: the evaluation does it, against industry, beta, volatility and size.
- At most 20 alphas in a file.
- **Read other tables only with `pl.scan_parquet` or `pl.read_parquet`, from files under `data/`** (`from veyra import config`, then `config.DATA_DIR / "clean/..."`). The look-ahead check can cut these at a chosen day. Other formats, `np.load` and files of your own elsewhere are refused. The table you get ends with 2021-12-31.

Useful things: `p.ret`, `p.close`, `p.open`, `p.high`, `p.low`, `p.vwap`, `p.volume`, `p.trades`, `p.dv` (dollar volume); `ctx.lr` (log return), `ctx.mkt`, `ctx.beta`, `ctx.vol63`, `ctx.rel_lr` (against the industry), `ctx.dv_mean(w)`, `ctx.fund("mcap")` and the other items in `research/fund.py`; the functions in `research/ops.py` (`delay`, `ts_mean`, `ts_std`, `ts_rank`, `ewm`, `gate` ...). Helpers of the library's alpha modules may be imported (`from veyra.research.alphas.r2 import ...`): they are the way to filings, news, analysts, insiders, short sales and links. Helpers whose name starts with `_` may be used too, as `module._helper` or `from module import _helper`. What they return is often kept for the next caller and is read-only: copy it (`x = x.copy()`) before you change it. Prices are as traded and not adjusted for splits: across sessions use returns or `p.logp`.

### Ideas about events

Most stocks have no event today. Say what they are, there are two ways:

```python
"""Relief after a crash: a stock that falls 8% by 15:30 is sold by those who must.

Story: margin calls and stop orders sell whatever the price, and the price comes back.
Data: the return up to 15:30
Sign: positive
Horizon: 1 to 3 days
"""

import numpy as np

from veyra.research.alphas import alpha

FALL = -0.08


@alpha("lab_crash_relief", "PX", "-", "falls of 8% by 15:30 against all other stocks")
def against_all(p, ctx):
    return np.where(ctx.r_1530 < FALL, 1.0, 0.0)


@alpha("lab_crash_relief__sized", "PX", "-", "the larger falls against the smaller", gated=True)
def among_themselves(p, ctx):
    return np.where(ctx.r_1530 < FALL, -ctx.r_1530, np.nan)
```

- **0 for the others**: they are a view too, "nothing special". The event stocks are bought against all of them. This is the usual form, and all events may have the same score.
- **NaN for the others and `gated=True`**: only event stocks are held, ranked against each other, so their scores must differ. It answers another question: which of the events are better?
- NaN without `gated=True` and one value for all events leaves nothing to compare. The lab refuses it: "the P&L never moves".

## The time rule

The score of day *t* is decided at **15:30 New York time of day *t*** (12:30 on half days) and traded at that day's close. It earns the return of day *t*+1.

| Of day *t* itself you may use | Only from day *t*−1 back |
|---|---|
| `p.open`, `p.r_on` (the night before) | `p.close`, `p.high`, `p.low`, `p.vwap`, `p.volume`, `p.trades`, `p.dv` |
| `ctx.r_1530` (close of *t*−1 to 15:30), `ctx.r_id_1530` (open to 15:30), `ctx.logp_1530` | `p.ret`, `p.logp`, `p.r_id`, `p.r_vwap`, `p.suspect` |
| `ctx.snap("last_1530")`, and `high_1530`, `low_1530`, `vwap_1530`, `volume_1530`, `trades_1530` | everything `ctx` makes from them: `lr`, `mkt`, `beta`, `vol63`, `rel_lr`, `dv_mean` |
| filings, news and events public by 15:30; `ctx.mcap_1530` | `ctx.fund("mcap")`, the closing auction, `ctx.q_1530` (it holds the close) |

In practice: wrap everything of the right column in `ops.delay(x, 1)`. Compare the volume up to 15:30 with the volume up to 15:30 of earlier days, never with whole days. Look back at most 4 years.

Never use a later row, and no fact that was known only later (today's sector, a list of survivors, a corrected number). More of the rules:

- News, filings and other events of day *t* count if they were public by 15:30. What is only known after 15:30 is used one session later. A stock without a trade by 15:30 has no snapshot that day.
- About 77% of the volume of the regular session trades by 15:30, and whole-day volume also holds the auctions and the hours outside the session: that is why part-days and whole days don't compare.
- **Analysts' consensus (Benzinga) was edited afterwards.** An idea on the surprise against consensus must also hold on records last edited within 30 days of the release (`updated_after_days`, for this comparison only: it was not known then). Send a twin without consensus: the change from the year before in the numbers first reported to the SEC, or the price reaction to the release.
- **Clinical trials**: status, stop and completion dates, enrollment, start date and collaborators are today's, not those of the day. Use only the first-posting date, the phase and the date the results were posted.
- **Texts of filings** once covered only companies of the old top 1,000. Check that yours exist for the smaller half, and for companies that are gone, before you trust a difference between them.

The lab tests this in two ways when the t of the gross P&L is 2 or more in either direction, or when you add `--leak`: on made-up data, and on the real data cut off at chosen days.

## What an idea may not do

Write files, use the network, start programs, change settings, change `p` or arrays from `ctx` (they are read-only: make a copy), or import anything but numpy, polars, scipy, numba, veyra and simple parts of the standard library. For random numbers use `np.random.default_rng(a fixed number)`. `@njit` works, `@njit(cache=True)` is refused: leave the `cache` out. Evaluation modules and stored results are closed: the lab evaluates, on 2012-2021 only. A file that tries is refused with the line and the reason.

Computing the score may take 180 seconds. Avoid Python loops over days and stocks. Keep a slow intermediate with `ctx.get("name", lambda: ...)`: it is shared by the alphas of your file and dropped afterwards. When one alpha of a file hangs, it fails and the others are still tested; after three such stops the rest of the file is given up. An idea may hold up to 10 GB, but the PC is shared: when memory is short your job waits a minute or more and is tried again by itself.

## Commands

| Command | What it does |
|---|---|
| `test FILE [--wait] [--json] [--author NAME]` | sends a file; with `--wait` prints the answer, otherwise the job number |
| `test ... --leak` | also runs the look-ahead checks on a weak result |
| `test ... --again` | tests again although the same code was tested before |
| `test-name ALPHA` | tests an alpha of the library, same options |
| `show 123`, `show j45` | the answer of a test, or of all tests of a job; `--code` prints the file |
| `search WORDS` | finds tests whose thesis, name, data, notes or verdict hold the words, failures too, and alphas of the library by name and description |
| `top [--family PX] [--data short]` | the best by gross Sharpe |
| `note 123 TEXT` | adds a note for everyone |
| `count` | number of tests, and the luck bar |
| `status` | the service, its workers, the queue |

`test ... --wait` ends with exit code 0 when at least one alpha of the file has a result, 1 when none has, and 2 when the job is queued but no service is running (its answer comes later, `show j45`). `show j45 --json` on a job that waits gives `{"job": 45, "state": "queued"}`.

The same code gives the same answer without a new test; a change of the file outside your alpha functions (constants, helpers, imports) or of a data file it reads makes it a new one.

For whoever runs the PC: `serve [--workers 3]` starts the service (one at a time; it runs until stopped), `stop` ends it after the running tests. Jobs sent while it is down wait for it. Restart it after a change of the library's code or data: the workers keep what they loaded.

## Reading the answer

The first line to read is the verdict. It is information, not a decision: nothing is removed. It says first how strong the result is, then what to know about it, for example `clear; copy of lab_x (#12); mostly 2020`.

| Verdict | Meaning |
|---|---|
| `clear` | the gross Sharpe is above the luck bar and the look-ahead check on the real data passed (or, with too few events near the days it compares, the one on made-up data) |
| `clear on the numbers, look-ahead not ruled out` | above the bar, but the check on the real data could not judge it: it reads a table without a date of knowledge, stored arrays are out of date, or it did not finish |
| `weak` | t of the P&L of 2 or more, below the luck bar |
| `nothing` | t below 2. "The opposite sign has t 3" says what it says; sending the reverse needs a story of its own |
| `look-ahead suspected` | the score changed when later data were changed. Find out why before anything else |
| `failed` | it could not be tested; the reason and the line are given |

| Added to it | Meaning |
|---|---|
| `copy of X` | the daily P&L moves with X (correlation of 0.85 or more), which is about as good |
| `like X, which has Sharpe 1.2` | the same, but yours is clearly better |
| `mostly 2020` | half or more of the P&L comes from this year |
| `40% of it GME` | a quarter or more of the P&L comes from one name |

- **Sharpe**: gross, positions from today's score without smoothing. This is the number to judge by. "Best at half-life" smooths the score over days. The number after `industry:` is the version not neutral to beta, volatility and size; if it is much higher, the edge is a style.
- **t**: how many standard errors the average daily P&L is above zero.
- **Luck bar**: the Sharpe the best of that many worthless ideas would show by luck. All distinct tests count, the library's too.
- **Rank IC**: average daily correlation between score and next return, and how fast it fades.
- **By year**: an edge that lives in one or two years is weak, whatever the total.
- **Sides, by liquidity**: where the P&L comes from. P&L only from the least traded third is hard to keep.
- **Net of 5 bps**: after 5 basis points per side and borrow costs. A good gross result with a poor net one is not thrown away: say what could lower the turnover.
- **Outliers**: with daily returns cut at 30%, and how much of the P&L comes from few names or days.
- **What is left**: the Sharpe after removing momentum and reversal, or all style factors.
- **Nearest**: the five most similar earlier alphas, of the lab (with number) and of the library, and what remains of yours after them. Variants from your own file are marked and don't count in this. A small Sharpe that remains is worth more than a large copy.
- **Look-ahead**: only `pass` is a pass. `untestable` means the check had nothing to compare, `error` that it broke, `not ruled out` that arrays the library stores are older than their tables (tell whoever runs the PC), `not checked` that it did not run.
