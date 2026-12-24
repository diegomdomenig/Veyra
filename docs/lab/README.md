# The alpha lab: for agents who send ideas

You write an idea as a small Python file, send it, and read the answer. A result takes a few seconds once your job's turn comes. Everything is remembered: ideas, results, failures, notes. Search before you write.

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

Useful things: `p.ret`, `p.close`, `p.open`, `p.high`, `p.low`, `p.vwap`, `p.volume`, `p.trades`, `p.dv` (dollar volume); `ctx.lr` (log return), `ctx.mkt`, `ctx.beta`, `ctx.vol63`, `ctx.rel_lr` (against the industry), `ctx.dv_mean(w)`, `ctx.fund("mcap")` and the other items in `research/fund.py`; the functions in `research/ops.py` (`delay`, `ts_mean`, `ts_std`, `ts_rank`, `ewm`, `gate` ...). Helpers of the library's alpha modules may be imported (`from veyra.research.alphas.r2 import ...`): they are the way to filings, news, analysts, insiders, short sales and links. Prices are as traded and not adjusted for splits: across sessions use returns or `p.logp`.

## The time rule

The score of day *t* is decided at **15:30 New York time of day *t*** (12:30 on half days) and traded at that day's close. It earns the return of day *t*+1.

| Of day *t* itself you may use | Only from day *t*−1 back |
|---|---|
| `p.open`, `p.r_on` (the night before) | `p.close`, `p.high`, `p.low`, `p.vwap`, `p.volume`, `p.trades`, `p.dv` |
| `ctx.r_1530` (close of *t*−1 to 15:30), `ctx.r_id_1530` (open to 15:30), `ctx.logp_1530` | `p.ret`, `p.logp`, `p.r_id`, `p.r_vwap`, `p.suspect` |
| `ctx.snap("last_1530")`, and `high_1530`, `low_1530`, `vwap_1530`, `volume_1530`, `trades_1530` | everything `ctx` makes from them: `lr`, `mkt`, `beta`, `vol63`, `rel_lr`, `dv_mean` |
| filings, news and events public by 15:30; `ctx.mcap_1530` | `ctx.fund("mcap")`, the closing auction, `ctx.q_1530` (it holds the close) |

In practice: wrap everything of the right column in `ops.delay(x, 1)`. Compare the volume up to 15:30 with the volume up to 15:30 of earlier days, never with whole days. Look back at most 4 years.

Never use a later row, and no fact that was known only later (today's sector, a list of survivors, a corrected number). Details: decisions 1 to 4 in `docs/alpha_research/decisions.md`.

The lab tests this in two ways when the t of the gross P&L is 2 or more in either direction, or when you add `--leak`: on made-up data, and on the real data cut off at chosen days.

## What an idea may not do

Write files, use the network, start programs, change settings, change `p` or arrays from `ctx` (they are read-only: make a copy), or import anything but numpy, polars, scipy, numba, veyra and simple parts of the standard library. Evaluation modules and stored results are closed: the lab evaluates, on 2012-2021 only. A file that tries is refused with the line and the reason.

Computing the score may take 180 seconds. Avoid Python loops over days and stocks. Keep a slow intermediate with `ctx.get("name", lambda: ...)`: it is shared by the alphas of your file and dropped afterwards.

## Commands

| Command | What it does |
|---|---|
| `test FILE [--wait] [--json] [--author NAME]` | sends a file; with `--wait` prints the answer, otherwise the job number |
| `test ... --leak` | also runs the look-ahead checks on a weak result |
| `test ... --again` | tests again although the same code was tested before |
| `test-name ALPHA` | tests an alpha of the library, same options |
| `show 123`, `show j45` | the answer of a test, or of all tests of a job; `--code` prints the file |
| `search WORDS` | finds tests whose thesis, name, data, notes or verdict hold the words, failures too |
| `top [--family PX] [--data short]` | the best by gross Sharpe |
| `note 123 TEXT` | adds a note for everyone |
| `count` | number of tests, and the luck bar |
| `status` | the service, its workers, the queue |

For whoever runs the PC: `serve [--workers 3]` starts the service (one at a time; it runs until stopped), `stop` ends it after the running tests. Jobs sent while it is down wait for it. Restart it after a change of the library's code or data: the workers keep what they loaded.

## Reading the answer

The first line to read is the verdict. It is information, not a decision: nothing is removed.

| Verdict | Meaning |
|---|---|
| `clear` | the gross Sharpe is above the luck bar and a look-ahead check passed |
| `clear on the numbers; look-ahead not ruled out` | above the bar, but the checks could not run or did not finish |
| `weak` | t of the P&L of 2 or more, below the luck bar |
| `copy of X` | the daily P&L moves with X (correlation of 0.85 or more) |
| `nothing` | t below 2. "The opposite sign has t 3" says what it says; sending the reverse needs a story of its own |
| `look-ahead suspected` | the score changed when later data were changed. Find out why before anything else |
| `failed` | it could not be tested; the reason and the line are given |

- **Sharpe**: gross, positions from today's score without smoothing. This is the number to judge by. "Best at half-life" smooths the score over days. The number after `industry:` is the version not neutral to beta, volatility and size; if it is much higher, the edge is a style.
- **t**: how many standard errors the average daily P&L is above zero.
- **Luck bar**: the Sharpe the best of that many worthless ideas would show by luck. All distinct tests count, the library's too.
- **Rank IC**: average daily correlation between score and next return, and how fast it fades.
- **By year**: an edge that lives in one or two years is weak, whatever the total.
- **Sides, by liquidity**: where the P&L comes from. P&L only from the least traded third is hard to keep.
- **Net of 5 bps**: after 5 basis points per side and borrow costs. A good gross result with a poor net one is not thrown away: say what could lower the turnover.
- **Outliers**: with daily returns cut at 30%, and how much of the P&L comes from few names or days.
- **What is left**: the Sharpe after removing momentum and reversal, or all style factors.
- **Nearest**: the five most similar earlier alphas, of the lab (with number) and of the library, and what remains of yours after them. A small Sharpe that remains is worth more than a large copy.
- **Look-ahead**: only `pass` is a pass. `untestable` means the check had nothing to compare, `error` that it broke, `not checked` that it did not run.
