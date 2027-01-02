# Veyra: project context for the website

**Who this is for:** an agent (or person) writing about Veyra for Diego's personal website. It explains what the project is, how it was built, what has been found so far, and what may and may not be said publicly. Read it first, then read the code and reports it points to.

**Last updated:** 2027-01-01. The project is active; this file is updated as results come in. Check `git log -- docs/PROJECT_CONTEXT.md` for the latest version. Where this file and a report disagree, the report (and the commit date) wins.

---

## 1. In one paragraph

Veyra is a private research platform for **statistical arbitrage in US equities**. It searches for "alphas" (small, repeatable signals that predict which stocks will do better or worse than their peers over the next days to months) and combines them into market-neutral long/short portfolios. It covers the 2,000 most liquid US common stocks (the first 1,000 until 2026-12-16) from 2004 to 2026.

The emphasis is on **research discipline**: every dataset is point-in-time (no survivorship or look-ahead bias), every test is counted, results are judged after realistic trading costs, and the later years are held back as a holdout that is opened only for finished strategies.

So far the platform has:
- built a clean data layer from raw market, SEC and alternative data;
- tested about 1,600 alpha variants across ten families;
- built daily strategies that reach an in-sample net Sharpe ratio of about 1.9-2.4 after costs (2012-2019);
- tested them once on a 2020-2021 "pseudo-holdout", where they made a net Sharpe of about 0.9-1.2;
- run three frozen strategies once on the sealed 2022-2026 holdout (2026-12-14), where they made a net Sharpe of about 0.3-0.4: still positive, but much weaker and not statistically significant.

**Reset (2026-12-16).** That holdout result was judged not good enough, so the research restarts on a wider base: the **top 2,000** stocks (same rules), an in-sample window of **2012-2023** checked by walk-forward validation inside it, and a new pure holdout of **2024-2026**. The 2020-21 pseudo-holdout is retired. Note that 2024-26 was already seen at strategy level in the 2022-26 test above, so the new holdout is not untouched; this is logged. Everything in §6-7 is the earlier top-1,000 work and stays as the record (git tag `u1000-final`).

## 2. Status at a glance (2027-01-02)

| Area | Status |
|---|---|
| Data platform (prices, universe, SEC, news, intraday) | Built and validated |
| Daily alpha library | Closed on 2026-12-31: the daily research starts afresh with a new method. The code, scores and reports of the old alphas were deleted that day; the code and most reports stay in the git history (tag `daily-alphas-final`) |
| New daily research (from 2027-01-02) | The test service ("lab") is ready for two kinds of daily alphas: decided at 15:45 and traded in the closing auction, or decided at 09:25 and traded in the opening auction. In-sample 2012-2023, out-of-sample 2024-2026. First round running: factor models, earnings releases, company figures. No results are published yet |
| Intraday (minute-level) research | Two agent research rounds done (in-sample); round 3: 177 of 185 rule families tested on 2012-2021; 13 chosen trades checked once on 2022-2023, nine held; the nine combined into one backtested book; two of five more trades from the second batch held as well; rounds 5 and 6 tested about 75 more ideas on held-back years 2018-2021, and their best were checked on 2022-2023: eight of thirteen held; a new backtested book of 22 trades, run once on the 2024-2026 holdout (see §6.2). Fifteen of them are tracked in paper since 2026-12-24; a paper account trades them since 2026-12-31. A sixteenth, on analysts' calls, is tracked from 2027-01-04 on without being traded. The local dashboard shows each one's record since then apart from its backtest |
| Daily strategies (equal weight, composites, strategy 1) | Closed and deleted on 2026-12-31 with the alphas they were made of; their results stay in §7 as history |
| 2022-2026 holdout test | **Done 2026-12-14** for three frozen strategies: net Sharpe 0.34-0.43 (see §7) |
| Round 2 alpha research, first wave (2026-12-17 to 12-19) | **Done**: 157 priority-A theses from 20 new idea catalogues, about 5,800 expressions tested on 2012-2021, one fixed expression per thesis (plus two runners-up) checked once on 2022-23 (see §6.0) |
| Reset to top 2,000 (2026-12-16) | Universe built; data being extended to the new names; four-part code review merged (look-ahead and cache fixes, about 850 tests passing) |
| Data fixes and rebuild 3 (2026-12-19) | **Done**: identity and point-in-time company fixes, a spinoff review, and research caches rebuilt for 2012-2023 |
| Strategy 1 on the top 2,000 (2026-12-20) | **Done**: alphas as model features (equal weight, ridge, XGBoost, LightGBM), searched in-sample, frozen, run once on 2024-2026: net Sharpe 0.28-0.37 (see §7) |
| Live trading | **None.** All results are backtests. A program trades the intraday strategy on a paper account since 2026-12-31, as a test of the machinery. Separately, an evening job calculates what each of the 16 intraday alphas on the list would have made that day by the backtest's rules and prices, so that its graph goes on day by day |

## 3. How the project was built

- **Timeline.** Started 2026-12-09; the history above was built over about a week of intensive work.
- **Who did what.**
  - Diego set the direction, made every research and data decision (universe, costs, windows, which data to buy, which LLM to use), and reviewed results.
  - The engineering and analysis were done with **Claude Code** (Anthropic's coding agent) as the main agent, which ran parallel research subagents for idea generation and alpha testing.
- **Stack.**
  - Python 3.12 with `uv`, `polars` (dataframes), `numpy`, `scipy`, `lightgbm` and `xgboost`.
  - Everything is stored as Parquet and NumPy arrays on a local machine.
  - 800+ automated tests.
- **Repository layout.**
  - `src/veyra/`: the package.
  - `tests/`: the tests.
  - `reports/`: generated research reports (the evidence for everything below).
  - `docs/`: plans and idea catalogues.
  - The data itself (`data/`) is local only and never committed (see §9).

## 4. Data platform

All data is **point-in-time**: a value is used only from the moment it was publicly known.

| Source | What | Notes |
|---|---|---|
| Massive.com (formerly Polygon.io) | Daily bars for every US stock 2004-2026, minute bars, tick-trade summaries, corporate actions, reference data | Raw data stored as received; a deterministic "clean layer" rebuilds total-return prices bit-identically. Validated against the vendor's adjusted series. |
| SEC EDGAR | Filing text (10-K, 10-Q, 8-K sections), XBRL fundamentals, insider trades (Form 4), 13F holdings, 13D/13G stakes, filing events | Market caps computed from EDGAR share counts (the vendor's point-in-time market cap was found to be wrong). Company-to-CIK links checked against EDGAR names. |
| Benzinga news (via Massive) | Headlines, channels, tickers, earnings calendar | Licensed for individual use only (see §9). |
| FINRA | Daily short-sale volume | |
| FRED, CBOE | Macro series, VIX | |
| Alternative data | FDA recalls, patents (PatentsView/KPSS), Hoberg-Phillips text-based industry peers, DoD contract announcements, congressional trading disclosures | Congressional data is for private research only (see §9). |
| LLMs (via OpenRouter) | News scored by TypeSafe Jev 1.14; filing text read by DeepSeek V4.1 Flash | Text anonymised before sending. Under $100 spent on LLM calls in total. |

**Data problems found and fixed along the way**, each of which would have quietly biased results:
- tickers reused by different companies (WM was Washington Mutual, now Waste Management);
- a vendor "filing date" that is actually the latest amendment;
- wrong point-in-time market caps;
- mislinked company identifiers (about 80 of them);
- spinoff adjustments that created fake +80% to +340% returns;
- after-hours trades in the daily VWAP.

These are documented in `README.md` ("limitations") and `reports/data_quality.md`, `reports/validation.md`.

**Universe.** The top 2,000 US common stocks by trailing dollar volume (the top 1,000 until 2026-12-16), formed monthly and point-in-time. It excludes ADRs, REITs, MLPs and funds, and requires a price of at least $5 (`src/veyra/universe.py`). Because delisted stocks are included, it is free of survivorship bias.

## 5. Research protocol (how we avoid fooling ourselves)

- **Windows since the reset (2026-12-16).** In-sample is 2012-2023: ideas are explored on 2012-2021 and the chosen version is checked once on 2022-2023. 2024-2026 is the sealed holdout, for frozen strategies only.
- **Daily alphas since 2027-01-01.** In-sample is all of 2012-2023; 2024-2026 is the out-of-sample test, opened only for chosen alphas and logged. There are two kinds:

  | | Closing kind | Opening kind |
  |---|---|---|
  | Decided | 15:45 (12:45 on half days) | 09:25 |
  | Traded | closing auction | opening auction |
  | News, filings and other events used | everything public by 15:45 | everything public by 09:25 |
  | Earns | close to next close | open to next open |

  Agents send ideas as small files to one service that holds all the data. It tests them in seconds, remembers every result and failure, raises the luck bar with every test, and looks for look-ahead by cutting the real data at chosen days. Opening alphas are also priced at 09:35, to show how much of the edge lives only in the opening print. How it works: `docs/lab/README.md`.
- **Three windows before the reset** (sections 6.1 to 7 use these unless they say otherwise).
  - **In-sample 2012-2019**: all exploration and tuning.
  - **Pseudo-holdout 2020-2021**: opened only for finalists, once each, every run logged.
  - **Holdout 2022-2026**: sealed in code until strategies were final; opened 2026-12-14 in a separate data area for three frozen strategies, each run once and logged (`reports/holdout/holdout_log.md`).

  The sealing is enforced by a guard module (`src/veyra/research/ph.py`) that refuses to read later dates. The log of every pseudo-holdout run is public in the repo: `reports/pseudo_holdout_log.md`.
- **Every trial counts.** The registry records every alpha configuration tested. It was emptied with the old daily alphas on 2026-12-31 and starts again at zero; until then it held 103,408 evaluations on the top 2,000 stocks and 13,971 on the top 1,000, all windows and smoothing settings together. New daily alphas are found on the same years, so those earlier tries should be kept in mind beside the new count. The count feeds a deflated Sharpe ratio, which asks whether the best result beats what luck alone would give after that many tries.
- **Robustness grids instead of best cells.** Each idea is tested on a small pre-declared grid: 3 parameter values × 2 transforms. It is judged on the **median** cell, with verdicts promising / robust / spiky / weak / dead. One lucky setting doesn't make an idea.
- **Realistic trading.**
  - Signals are computed at **15:30** and traded into the close (15:30-16:00 VWAP plus the closing auction), so there is no same-close look-ahead. (The new daily alphas: 15:45 or 09:25, see above.)
  - Costs come from a model of spread and market impact at $100M, plus a 50 bps a year borrow fee for shorts.
  - Every result is also reported with a one-day delay.
- **Neutrality.** Portfolios are dollar-neutral and neutralised to industry, beta, volatility and size, so results are not a disguised market or factor bet.
- **Gross vs net.** Alphas are kept or dropped on their **gross** (before-cost) signal, because costs are managed when alphas are combined and smoothed. Strategies are judged **net** of costs.

## 6. The alpha library: what works and what doesn't

*The daily alphas of 6.0 and 6.1 are the record of finished work. Their code and reports were deleted on 2026-12-31 for a fresh start; the paths named there exist under the git tag `daily-alphas-final`.*

### 6.0 Round 2 on the top 2,000 (2026-12-17 to 12-19)

After the reset, about 2,100 new alpha theses were written in 20 catalogues, one per data cluster (prices, fundamentals, filings, insiders, 13F holdings, short selling, news, analyst actions, macro and ETFs, alternative data, cross-source ideas). The first wave implemented and tested the **157 priority-A theses whose data was ready**, each by its own research subagent working to a shared brief.

- **Protocol.** Exploration on 2012-2021 only. Each thesis states its prediction and the result that would make it doubtful *before* any test, then fixes one main expression by judgement (breadth, consistency, a plateau over nearby settings, not just the top Sharpe) before a single logged look at 2022-2023. 2024-2026 stayed unread in this round. Every expression and every 2022-23 look is counted.
- **Point-in-time checks.** Besides the automated leak tests, each thesis rebuilds its inputs on data cut at several dates and requires zero differences from the full build. These checks found and fixed several subtle look-aheads before evaluation, and showed that several strong-looking old-library alphas had traded on the same closing price they read.
- **Results in one line.** Many catalogue theses failed their own doubt test; the useful findings were often a narrower or different expression found along the way. Fast price-reaction and 15:30 reversal ideas, and most analyst-rating ideas, looked good on 2012-2021 and weakened or reversed on 2022-23. Slower fundamentals ideas (cash profitability, inventory versus sales, peers' earnings surprises as a nowcast for late reporters) held up best.
- **Status.** No alpha has been kept or dropped yet; that selection, a batch of data fixes and a full re-run come next, before any strategy is built. Per-thesis reports: `docs/alpha_research/reports/`; decisions: `docs/alpha_research/decisions.md`.

About 1,580 alpha variants are registered (many are grid cells of one idea). An idea catalogue of about 175 literature-based ideas (`docs/research_ideas.md`) plus about 230 newer ideas (`docs/daily_ideas/`) drove the work.

### 6.1 Families and verdicts (daily, in-sample 2012-2019)

**Price-based classics.** These are the first 36 alphas (`src/veyra/research/alphas/momentum.py`, `reversal.py`, `statarb.py`, `fundamental.py`):
- Short-term reversal, 12-month momentum, low-volatility/beta (BAB, IVOL) and profitability (gross and cash profitability, accruals, earnings surprise) all show up.
- A 40-alpha non-redundant library made an equal-weight gross Sharpe of about 2.0.
- Classic pairs trading and PCA-residual mean reversion (Avellaneda-Lee) made a gross Sharpe of 0.6-0.8, but traded about 25% of the book a day, so they were **negative after costs**. They were not carried forward.

**Relationship alphas.** These trade a stock on what its linked companies did (`reports/relations.md`, `src/veyra/research/alphas/rx/`). Links come from:
- competitors named in 10-Ks;
- supplier/customer mentions;
- 10-K text similarity;
- shared active 13F holders;
- news co-mentions;
- fundamental similarity;
- statistical peers.

The best contribution of the project so far:

| Finding | Result |
|---|---|
| Slow relationship alphas (39 of them) | Equal-weight gross Sharpe 2.51, correlation 0.06 with the existing library, about 93% of their predictive power left after a one-day delay, turnover 3-10% a day |
| Library plus slow relationship alphas | Gross Sharpe rises from 2.0 to 3.1 |

Examples:
- `rx_own_press_peer21_orth`: peers by common active fund holders, 21-day returns. Gross 1.67, net 0.85.
- `rx_sim_txt_mom_combo_xown`: 10-K text-similar peers' momentum. Gross 1.29.
- `rx_event_comp_news`: news-linked peers' earnings news. Gross 1.09.

The theme is that **news reaches linked firms slowly**, over weeks to months, when the link is specific.

**"Daily ideas" build.** About 230 idea grids and about 1,400 evaluated alphas (`reports/daily_ideas/summary.md`), built by four parallel agents. Ideas that passed and are new ("Tier A") include:
- changes in 10-K risk-factor text;
- geographic-segment momentum;
- intraday-slot momentum;
- industry return seasonality;
- copying 13F filers on filing day;
- tax and cash-flow surprises;
- hedge-fund crowding unwinds.

Many others were weak or dead, and the report lists them honestly, including wrong-sign results.

**LLM-read filing text.** Four ideas, **none worked** (`reports/llm_text_alphas.md`). A cheap LLM read about 146,000 filing excerpts for $26:
- companies dropping metrics from earnings releases;
- new firm-specific risk factors;
- stated capex plans;
- stated buyback plans.

All were dead or weak in-sample, even though the LLM's reading agreed 80-90% with a stronger model. The information was already in prices by the time it reached a filing. The write-up also documents that masking company names doesn't stop the LLM recognising an earnings release (39 of 40), which is a look-ahead risk for any LLM-based backtest.

**Intraday-derived daily alphas.** These come from tick and minute data (`reports/intraday/ix.md`). The best are retail order-flow imbalance, range shocks and realised kurtosis. As a set they made gross Sharpe 3.4-4.2, and much of that is new relative to the daily library.

### 6.2 Intraday (minute-level) event strategies, in-sample only

Two research rounds tested sparse, triggered trades held from minutes to a day (`reports/intraday/summary.md`, `reports/intraday/finalists.md`). Measured in basis points (bp) per trade after a quote-calibrated cost model:

| Candidate | Gross bp/trade (t-stat) | Net bp |
|---|---|---|
| Insider open-market purchases filed overnight, bought at the open | 37.8 (6.9) | 33.8 |
| Fading over-extended moves without news in volatile stocks | 34.1 (6.3) | 25.3 |
| Following large earnings gaps from the opening to the closing auction | 23.8 (3.8) | 21.2 |
| Trading overnight gaps that an LLM news score agrees with | 25.9 (4.6) | 13.0 |

The cross-cutting pattern: **gaps with news keep going, moves without news reverse.**

None of these has been tested outside 2012-2019 yet. They are candidates, not results.

**Round 3 (ideas 2026-12-20, first tests 2026-12-22).** Four agents, starting from a clean slate (no earlier results shown), wrote 483 intraday theses for a book of about $1M on the top 2,000 plus 33 ETFs (`docs/alpha_research/intraday3/ideas/`): lead-lag between related stocks and assets (118), forced and predictable flows such as auctions, rebalances and dividends (99), news, filings, earnings, insider and analyst events (160), and single-stock and ETF time-series rules (106). Holding periods run from minutes to days, chosen per thesis; many use the opening and closing auctions to keep costs near 1 bp a side.

The theses were grouped into 185 rule families. The 56 that hold a top-priority thesis and need no paid AI reading have been backtested on **2012-2021 only** (604 variants of 88 theses). Averages per trade, hedged, before costs, with the modelled cost of a $25,000 trade beside them:

| Trade | Gross bp (t-stat) | Modelled cost bp |
|---|---|---|
| Closest smaller peers of a company that reported the evening before, open to close | 22.8 (8.6) | 4.2 |
| Insider purchases filed overnight, open to close | 28.1 (7.0) | 4.8 |
| Insider purchases filed during the day, bought at once, out at the close | 31.7 (7.3) | 12.2 |
| Analyst rating changes before the open, ranks 1,001-2,000, open to close | 33.0 (6.0) | 4.5 |
| Limit orders in the opening auction far from fair value, out at 10:30 | 17.0 (5.7) | 9.4 |
| Short yesterday's most noticed names (news, move, volume) with a high share of retail trades, open to close | 10.4 (5.5) | 4.8 |

What they share: information travels slowly between linked companies; moves with news continue and moves without news reverse; and entering in the opening auction often decides whether a trade survives its costs. Signed order flow added little.

These are in-sample figures, and the versions shown were picked after seeing the results.

**The one-time check on 2022-2023 (2026-12-22).** Thirteen trades were fixed in the code beforehand and each run once, with unchanged settings. **Nine held, positive in both years; four did not.** Backtested averages per trade, hedged:

| Trade | 2012-21 gross bp (t) | 2022-23 gross bp (t) | 2022-23 net bp |
|---|---|---|---|
| Closest smaller peers of an evening reporter, open to close | 22.8 (8.6) | 31.9 (4.5) | 27.8 |
| Peers of a large name that moved after hours, open to close | 22.2 (4.6) | 33.2 (3.8) | 28.9 |
| Insider purchases filed overnight, open to close | 28.1 (7.0) | 34.9 (4.0) | 30.1 |
| Insider purchases filed during the day, out at the close | 31.7 (7.3) | 55.6 (6.1) | 43.1 |
| The same, held 3 sessions | 71.7 (4.4) | 117.2 (4.6) | 104.2 |
| Overnight guidance changes, open to the next close | 35.5 (4.0) | 109.9 (3.1) | 105.1 |
| Pre-open news the pre-market barely traded, to the close | 19.4 (4.8) | 28.0 (3.0) | 12.5 |
| Analyst rating changes, ranks 1,001-2,000, open to close | 33.0 (6.0) | 29.0 (2.6) | 24.6 |
| Fading large gaps without news, to 10:30 (170 trades) | 53.8 (4.2) | 76.8 (1.9) | 63.2 |
| Resting limit orders, 200 largest names | 5.0 (6.0) | 0.5 (0.4) | -1.5 |
| Limit orders in the opening auction | 17.0 (5.7) | -6.7 (-1.3) | -15.4 |
| Short the most noticed names with a high retail share | 10.4 (5.5) | -7.2 (-1.4) | -12.0 |
| Short attention names that gap up without a new event | 20.1 (3.9) | -21.4 (-1.8) | -26.2 |

Trades on information that spreads slowly held; trades that fade attention or supply liquidity mostly did not. Two of the nine are weak evidence: the gap fade has few trades and loses without its ten best days, and the rating trade has a median near zero. Two years are too few to conclude that the edges grew. Details: `docs/alpha_research/intraday3/check_2022_2023.md` and `summary_2012_2021.md`.

**The nine in one book (2026-12-22).** Backtested on 2012-2023 with $1M of capital, $25,000 a trade and at most $1M of open stock positions: 27.6% a year before costs and 21.3% after modelled costs, net Sharpe 3.3, largest loss from a peak 10.8%. The trades are close to independent (average correlation 0.06). **These figures are in-sample and flattering:** the nine were kept because they worked in 2022-2023. In a simpler equal-risk comparison, the 2022-2023 net Sharpe is 5.0 with the nine but 3.1 with all thirteen trades fixed beforehand. Three quarters of the money enters in opening auctions at an assumed cost of 1 bp; 10 bp more per trade would cut the net return to 12.2%. Details: `docs/alpha_research/intraday3/book_2012_2023.md`.

**The second batch (2026-12-22).** 121 of the 126 remaining families, none with a top-priority thesis, tested on **2012-2021 only** (1,481 variants of 235 theses). Few beat their costs clearly, as expected. These held up when checked for look-ahead, for dependence on a few days and for overlap with the nine:

| Trade | Gross bp (t-stat) | Without the ten best days | Modelled cost bp |
|---|---|---|---|
| Unexplained volume spike in the closing auction, faded for 3 sessions | 20.7 (4.6) | 13.8 | 4.5 |
| Dividend raises of 10%, first dividends and cuts, followed for 3 sessions | 42.5 (4.3) | 28.3 | 13.8 |
| First analyst coverage at hold or sell on a thinly covered stock, short 3 sessions (small capacity) | 67.6 (4.7) | 43.1 | 5.7 |
| Rating change on an industry leader, traded in peers the same broker covers, 3 sessions | 38.8 (4.1) | 26.4 | 10.5 |
| After-hours move on evening results, followed from the open to 10:00 (the thesis was to fade it, so this is a new idea found in the same data) | 36.2 (5.9) | 28.7 | 10.3 |

**Checked once on 2022-2023, fixed beforehand: two of the five held.** The dividend trade made 94.9 bp gross (t 4.0), positive in both years. The coverage short made 131.2 bp (t 2.8), but on only 119 trades and mostly in 2022. The auction spike (2.7), the after-hours move (3.3) and the broker's peers (-29.8) showed no edge. Over both checks, 11 of 18 trades held. Details: `docs/alpha_research/intraday3/check2_2022_2023.md`.

Pure price patterns and signed order flow gave real but very small effects, below the cost of trading. Details: `docs/alpha_research/intraday3/summary_second_batch.md`.

**Rounds 5 and 6 (2026-12-22 and 23): ideas from conversations, and a stricter test.** Pairs of AI agents discussed one area each and attacked each other's ideas; fresh critics then cut the list. The protocol was tightened as well:
- ideas are formed and first tested on **2012-2017 only**;
- the rule, its control and a pass mark are then committed to the repository;
- only after that is it priced once on **2018-2021**, and every result is written down, passed or not.

Round 6 looked for trades *inside* the trading day and for ways to save true effects that costs eat. About 58 of its ideas reached 2018-2021 and about 25 met their pass mark, which come down to roughly 16 different trades, because several are the same bet in another form. Backtested averages per trade, hedged, before costs:

| Trade | 2012-17 gross bp (t) | 2018-21 gross bp (t) | Modelled cost bp |
|---|---|---|---|
| Results or an earnings call today: follow the day's move from the close to the next open | 12.0 (15.4) | 14.7 (11.3) | 3.8 |
| Limit orders in the opening auction for peers of a company with overnight news (round 5) | 18.5 (15.7) | 20.7 (11.8) | 3.9 |
| Short the deepest opening gaps, only in stocks that individual investors trade a lot | 49.9 (6.8) | 36.5 (3.4) | 5.3 |
| One broker's rating changes: followed in stocks individuals trade, faded in stocks that funds hold | 16.9 (3.4) | 24.3 (3.5) | 2.8 |
| Buy the fourth or later stock of a sector to fall 8% within a day | 57.5 (2.9) | 92.2 (4.1) | 12.5 |
| Dividend payers whose opening auction swelled on past pay dates, held over the night before the next one | 10.4 (7.5) | 14.1 (3.1) | 4.8 |
| Cash flow statement missing from the earnings release, traded when the filing brings it | 61.4 (5.0) | 55.1 (2.3) | 5.4 |

These are not independent proof: some parent trades had been seen on the later years before, and with this many tries a few passes are luck.

**The check of rounds 5 and 6 on 2022-2023 (2026-12-23).** The rules were committed before the look. Of the fourteen approved trades, eight held, three were positive but weak and three failed. Backtested averages per trade, hedged, before costs:

| Trade | 2012-17 / 2018-21 gross bp | 2022-23 gross bp (t) | Modelled cost bp |
|---|---|---|---|
| Opening-auction limit orders for peers of a company with overnight news | 18.5 / 20.7 | 26.7 (9.0) | 3.9 |
| Results or an earnings call today: hold the day's move overnight | 12.0 / 14.7 | 13.8 (6.7) | 3.8 |
| Dividend payers with swollen opening auctions on past pay dates | 10.4 / 14.1 | 12.4 (4.4) | 4.8 |
| Rating changes, ranks 1,001-2,000, without shorts in stocks held by funds | 55.9 / 34.3 | 44.7 (3.6) | 4.5 |
| Downgraded stocks held by funds, bought | 20.8 / 36.9 | 25.6 (2.5) | 4.8 |
| Into the dividend pay date (long) | 29.7 / 18.7 | 20.1 (1.8) | 6.0 |
| Out of the dividend pay date (short) | 18.2 / 19.1 | 19.5 (2.3) | 5.5 |
| Short stocks up 5% since the open without news | 34.2 / 29.2 | 27.5 (2.1) | 12.7 |
| Weak: missing cash flow statement (only 55 trades) | 61.4 / 55.1 | 72.2 (2.4) | 5.9 |
| Weak: fourth or later faller of a sector | 57.5 / 92.2 | 23.2 (1.2) | 11.5 |
| Weak: short the deepest gaps in stocks individuals trade | 49.9 / 36.5 | 21.1 (1.3) | 6.0 |
| Failed: one broker's rating changes, by who holds the stock | 16.9 / 24.3 | -11.0 (-1.1) | 2.9 |
| Failed: a nightly list of price and flow signals, by limit order at the close | 7.8 / 6.0 | 1.4 (1.0) | 3.5 |
| Failed: rises on heavy retail buying without news, held overnight | 18.5 / 26.5 | -4.2 (-0.6) | 5.5 |

The pattern of round 3 repeats: trading on facts that few have read yet held, selling what individual investors are excited about mostly didn't.

**The new book (2026-12-23).** 22 trades of rounds 3 to 6 that held or stayed positive, backtested on 2012-2023 with $1M of capital, $25,000 a trade and at most $1M of open stock positions: 44.0% a year before costs, 33.7% after modelled costs, net Sharpe 5.5, largest loss from a peak 7.3%. **These figures are in-sample and flattering**, because the trades were kept for working in 2022-2023. An equal-risk mix of all 48 trades fixed before their look, losers included, made a net Sharpe of 5.4 on 2012-2021 and 3.7 on 2022-2023. Another 10 bp of cost per trade would halve the net return to 16.9%. The main risk is the opening auction: one trade brings almost a third of the profit and earns about half of that in the first five minutes after the auction, so it depends on really getting the auction price. Details: `docs/alpha_research/intraday6/check_2022_2023.md`.

**The frozen book on the 2024-2026 holdout (2026-12-23): about half the return, still clearly positive.** Trades and settings were committed first and the combined book was run once (backtest, 2 January 2024 to 8 December 2026, after modelled costs):

| | Net return a year | Net Sharpe | Largest loss from a peak |
|---|---|---|---|
| 2012-2021, in-sample | 32.5% | 5.3 | 7.3% |
| 2022-2023, used to choose the trades | 39.7% | 6.2 | 2.5% |
| **2024-2026, holdout** | **18.8%** | **2.8** (t 4.6) | 7.7% |

By year 19.7%, 27.2% and 9.0%; the second half of 2026 lost money. 5 bp more cost per trade would leave 9.5% a year, 10 bp more nothing, so the result hangs on fills that only real orders can test. Looked at one by one afterwards, 17 of the 22 trades earned more than their cost, four earned less than it and one lost money. The trade that makes 72% of the book's holdout profit (peers of companies with overnight news, by limit order in the opening auction) earned nothing in the second half of 2026; the cause is not known. The insider trades lack data after 1 October 2026.

**The strategy now: 15 trades (2026-12-23).** The owner removed the five weak ones, and two more without which the strategy does better in every period: one paid almost its whole edge in costs, the other tied up capital for six nights. Positions are sized by each stock's volatility, and every quarter each trade type gets a weight half way between neutral and the best mean-variance mix of its last two years. Backtest, $1M, after modelled costs: 27.5% a year and a net Sharpe of 6.3 on 2012-2021 (in-sample), 35.1% and 7.4 on 2022-2023, 23.0% and 4.5 on 2024-2026 (computed again the same evening after three errors in the data and the bookkeeping were corrected; before, 24.2% and 4.6 on 2024-2026). The last figure flatters, because trades were removed and the weights adopted after looking at those years; only paper and live trading can test this version fairly. It makes about 80 trades a day. Details: `docs/alpha_research/intraday6/book_2024_2026.md`.

What failed is as telling. A rule with a t-statistic of 9 on 2012-2017 earned nothing afterwards, because the reason behind it had already been refuted. Pairs trading within the day, trades during earnings calls and the last half hour of index funds all faded. And waiting limit orders turned out to have been flattered by our own simulator: some fills rested on stray prints at which nobody could have traded. A stricter fill rule took most of their profit away, and every later rule with a waiting order is now checked that way.

**Does a change in news sentiment predict returns? (2027-01-01)** No. A fixed word list scored every article on a company since 2010, and the newest article's tone was compared with the company's own recent average. On 2012-2021 (backtest, before costs, hedged) the tone itself was worth about 5 to 8 bp a trade, and the change added nothing for company stories. For analyst items a change looked strong, but it failed on 2022-2023. The tone itself held there (5.4 bp from the close to the next open, 1.6 after modelled costs), which is too little to trade alone. One by-product held: the first analyst item on a company in 60 sessions (28 bp on 2012-2021, 32 on 2022-2023, t 2.4, about three trades a day). It was one of about 2,000 combinations tried, so it is a lead and not a finding. Details: `docs/alpha_research/sentiment/`.

**A new alpha out of that study: analysts' calls weighted by the broker's record (2027-01-01).** Each morning's upgrades, downgrades and price target changes count with what the same broker's calls of that kind were followed by in 2012-2017. The sentiment study added one filter: leave out a call that only repeats the tone of the analysts' calls of the 20 sessions before. Backtest, hedged, from the opening to the closing auction, gross and after modelled costs: 11.6 and 7.5 bp a trade on 2018-2021, 18.7 and 14.5 on 2022-2023, 15.9 and 11.8 on 2024-2026, about 14 trades a day. 2012-2017 shows 26.3 bp, which flatters, because the brokers' records come from those years. The filter was one of about 2,000 combinations tried, and the later years had partly been looked at before, so only the days to come can test it fairly. It is tracked in paper beside the 15 alphas and is in no strategy.

## 7. Strategies: combining alphas

*History. These daily strategies were deleted on 2026-12-31, with their code, forecasts and reports (code and reports: git tag `daily-alphas-final`).*

The 70 alphas with positive net Sharpe in-sample were combined into one market-neutral book traded at 15:30.

**Ways of combining, compared in-sample** (net Sharpe after the cost model):

| Method | Net Sharpe 2012-2019 |
|---|---|
| Equal weight of alpha scores, smoothed | 1.90 |
| Equal weight through a cost-aware portfolio optimiser | 1.88 |
| Ridge regression weights + optimiser | about 1.5 |
| LightGBM + optimiser | about 1.5 |

The simplest method won. Learned weights overfit.

**Composite ("super-alpha") strategies, 2026-12-14.**
- **The problem.** Many alphas are near-duplicates: 70 alphas behave like only about 18 independent bets.
- **What was built.** Alphas whose profits correlate above 0.5 were merged into equal-weight composites, so a crowded idea gets one vote. A second version splits fast signals (reversals) from slow ones (momentum, fundamentals, relationships) into two books, each smoothed on its own, and nets their trades.
- **In-sample result.** Net Sharpe 2.27 (one book) and 2.38 (fast + slow netted), against 1.90 for plain equal weight.

**Pseudo-holdout 2020-2021.** Each strategy was run once, logged (`reports/pseudo_holdout_log.md`):

| Strategy | In-sample net | 2020-21 net | 2020 | 2021 |
|---|---|---|---|---|
| Equal weight, smoothed | 1.90 | **1.14** | 2.01 | −0.02 |
| Equal weight + optimiser | 1.88 | 0.85 | 1.61 | 0.13 |
| Composites, one book | 2.27 | 0.90 | 1.98 | −0.58 |
| Composites, fast + slow netted | 2.38 | **1.16** | 2.33 | −0.41 |

The equal-weight strategy earned about 5.4% a year net at 4.7% volatility in 2020-21. All four strategies made money over the two years, but 2021 was flat to negative.

**What 2021 taught**:
- **What lost.** Peer momentum alphas, about a third of the book, lost in 2021, when momentum crashed market-wide.
- **What won.** Reversal and fundamental alphas did well (2021 gross Sharpe 0.7-0.9).
- **Why composites didn't help.** They did reduce the momentum weight, but they also cut reversal, and they gave more weight to single, newer alphas from the large data-mining round, which were flat in 2021. The lesson recorded: a lone alpha found among hundreds of tries carries more selection bias than a cluster of alphas that confirm a known effect.
- **Typical decay.** In-sample Sharpe of about 2 falling to about 1 out of sample is typical: part of the in-sample edge is selection.

**Holdout 2022-2026 (data to 2026-12-08), 2026-12-14.** The three strategies were frozen (code, alpha list and settings fixed, in-sample Sharpe reproduced exactly) and each run once on the holdout. Every run is logged in `reports/holdout/holdout_log.md`. Net under the cost model:

| Strategy | In-sample net | 2020-21 net | **2022-26 gross** | **2022-26 net** | Net return / yr | Volatility / yr |
|---|---|---|---|---|---|---|
| Equal weight, smoothed | 1.90 | 1.13 | 0.74 | **0.34** | 1.2% | 3.6% |
| Composites, one book | 2.27 | 0.87 | 0.86 | **0.43** | 1.2% | 2.8% |
| Composites, fast + slow netted | 2.38 | 1.17 | 0.75 | **0.34** | 0.7% | 2.2% |

Net Sharpe by year:

| Strategy | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| Equal weight, smoothed | 0.10 | −0.79 | 0.49 | 0.88 | 0.60 |
| Composites, one book | 0.33 | −0.60 | 0.30 | 0.85 | 0.84 |
| Composites, fast + slow netted | 0.24 | −0.66 | 0.07 | 0.85 | 0.73 |

What this says:
- **The edge survived but shrank.** Gross Sharpe fell from about 2.5-3.0 in-sample to about 0.75-0.85, and costs take about half of what is left. Over five years the t-statistic of net returns is about 0.75-0.95, so the holdout result is **not statistically distinguishable from zero**.
- **2023 lost in all three; 2025-26 was steadily positive** (net Sharpe about 0.6-0.9).
- **Composites did slightly better** than plain equal weight (0.43 vs 0.34), but the difference is small.
- **Two alphas went blank** late in the holdout because their input data stopped: one relied on news headlines stating the old analyst price target (which stopped appearing in 2025), the other on patent data that ends in 2024. They were left as frozen rather than fixed after the fact.
- The 2020-21 figures here differ slightly from the earlier pseudo-holdout log (1.14 / 0.90 / 1.16) because one intraday-slot alpha that was wrongly blank in 2020-21 now has data.

**Strategy 1 on the top 2,000, 2026-12-20**. This was a pipeline test after the reset, not a strategy meant for trading.

- **Inputs.** 34 alphas from the round-2 library were used as features. One more was dropped before the holdout because its input data stopped in 2026.
- **Models.** Four models predict each stock's 1- or 5-day industry-relative return: equal weight, pooled ridge regression, XGBoost and LightGBM.
- **Validation and choices.** Each model was validated walk-forward on 2012-2023 (refit every January, 2016-2023 test years). XGBoost settings were chosen from a flat region of a 70-setting search, not from the best point.
- **Freeze and look.** Each model was frozen with a smoothed, cost-aware book at $10M, then run once on 2024-2026 (data to 2026-12-08). 109 strategy trials were counted.

| Strategy | In-sample net (2016-23) | **2024-26 gross** | **2024-26 net** | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| Equal weight | 1.23 | 0.93 | **0.37** | 0.76 | 0.20 | 0.29 |
| Ridge regression | 0.80 | 0.86 | **0.29** | 0.68 | 0.15 | 0.20 |
| XGBoost | 0.44 | 0.91 | **0.28** | 1.09 | -0.01 | 0.04 |
| LightGBM | 0.17 | 1.16 | **0.35** | 1.02 | -0.05 | 0.33 |

What this says:
- **Machine learning did not beat equal weight.** In-sample, the simple average of the alphas won clearly. Out of sample, all four are within noise of each other.
- **The edge is out of sample but small.** Net Sharpe 0.3-0.4 over about three years is not statistically distinguishable from zero.
- **Costs and smoothing.** Unsmoothed, every model's gross Sharpe on the holdout is about 1.2, but trading every signal change costs more than it earns. Smoothing the book (half-life 10 days) cuts trading cost by about three quarters and is what makes the net positive.
- **How it trades** (equal weight, $10M). It holds about 1,980 stocks, roughly half long and half short, at about $5,000 each. The smoothing nudges almost every position a little each day: about 1,975 names get a trade, but the median trade is about $150. About 430 names make half of a day's traded value, and only about 12 trades a day are $1,000 or more. Daily turnover is about 4% of the book (an average holding of about 50 trading days). Trading costs are about 1% a year and borrow about 0.5%; beta to the market is about zero.

**Data faults fixed, strategy 1 rescored (2026-12-22).** A code review found eleven faults in the data and alphas, four of them touching strategy 1; all are fixed. On the corrected data the same four frozen models give an in-sample (2016-2023) net Sharpe of 1.24 (equal weight, was 1.23), 0.82 (ridge, 0.80), 0.48 (XGBoost, 0.43) and 0.11 (LightGBM, -0.01 when frozen). The conclusions don't change. 2024-2026 was not looked at again, so the table above is the record. Details: `docs/alpha_research/code_review_2026-12-21.md`.

## 8. What's next

1. **Daily research: a fresh start.** The old daily alphas were deleted on 2026-12-31; new ones are looked for since 2027-01-02 with a new method: several agents work in loops (ask, test, look closely, learn) on one shared test service, for the closing and the opening auction (§5).
2. **Data for the top 2,000: done.** Minute bars, trade features (per day and per 5 minutes) and measured spreads cover the wider universe, and the research caches are rebuilt for 2012-2023.
3. **Alpha quality**: better general alphas from the data already held, judged by walk-forward validation.
4. **Daily strategies** come again once there are new alphas, judged against a simple equal-weight mix, which nothing beat last time (§7).
5. **Intraday round 3 (in progress):** the 483 theses are grouped into 185 families with common testing rules; 177 are tested on 2012-2021, 11 of 18 chosen trades held on 2022-2023, and nine of them are combined into one backtested book. Next: add the two new ones to the book, the real cost of opening-auction orders, and the three families that need AI reading. Options data when available.
6. **Intraday round 4 (2026-12-22):** six agents proposed 364 new ideas from the round-3 results; 204 were tested the same day on 2012-2021 in 1,175 variants (`docs/alpha_research/intraday4/summary.md`). The clearest leads, all in-sample and unconfirmed: peers of companies with overnight news, big falls on news that keep falling through the day, the mechanical price path around dividend pay dates, and heavy retail buying held overnight. Many are small in capacity, because they rely on opening auctions of smaller stocks. Next: one fixed check on 2022-2023.
7. **Intraday round 5 (2026-12-22):** eight pairs of AI agents each discussed one area for about 20 turns, proposing and attacking each other's ideas. The result is 77 ideas and about 200 rejected ones (`docs/alpha_research/intraday5/ideas.md`; the conversations are in `talks/`). The 18 strongest were tested the same night (see §6.2). The pairs also uncovered faults in our own data, such as correct ownership filings that a safety filter had thrown away. The ownership filter and a month of misread auction records (spring 2016) were repaired the same day; retail-trade marks that many small stocks lost in 2016-2018 can't be recovered and are now flagged.

8. **Intraday round 6 (2026-12-22 and 23):** trades inside the day, from three waves of agent conversations; results in §6.2. All off-exchange retail trades of 2012-2021 were read once more (95 billion trades) to measure how individual investors trade, and a last small wave of ideas, already tested, builds on that. The best survivors were checked on 2022-2023 and combined into a book of 22 trades. The frozen book was then run once on 2024-2026. Next: simulated trading with a broker's paper account; the trading program for it was audited and rebuilt on 2026-12-23. It now runs all 15 trades, each checked against the backtest on 2012-2021 trade by trade, and it is rehearsed on past sessions with failures on purpose. The broker's paid plan, which auction orders turn out to need, would lower the 2024-2026 backtest from 24.2% to 19.5% a year (net Sharpe 4.6 to 3.7).

## 9. Publishing rules (please follow)

**Safe to publish:**
- the description, method, architecture and lessons in this file;
- aggregate backtest statistics (Sharpe ratios, returns, turnover) clearly labelled with their window (in-sample 2012-2019, pseudo-holdout 2020-21, holdout 2022-2026);
- the 2022-2026 holdout results and the strategy-1 2024-2026 results in §7, always with the in-sample figures beside them and the note that they are not statistically significant;
- charts of aggregate strategy P&L;
- names and plain descriptions of alpha ideas;
- links to code in the repository, if Diego chooses to make it public.

**Not safe to publish:**
- **Raw or derived data.** Massive data is licensed for personal, non-commercial use. Benzinga news is licensed for individual use only: never quote or reproduce headlines, article text or per-article scores. Congressional trading data is for private research only (federal law forbids commercial use).
- **Secrets.** API keys, `.env` contents, or anything under `data/`. The data folder is not in the repository; don't try to reconstruct it.
- **Personal details.** Diego's email address or other personal details beyond what he chooses for the site.
- **Return claims without their label.** Say "backtested" and give the window and the cost assumption. Never say "returns" as if earned with real money: there is no live trading. Don't present in-sample numbers as expected performance.
- **Investment advice framing.** Veyra is a personal research project, not a fund or a product.

**Honest framing.** The strongest story is the process:
- a point-in-time data platform;
- breadth of tested ideas, including the failures;
- a sealed holdout with a public log of every look;
- an honest out-of-sample record: net Sharpe about 1.9-2.4 in-sample, about 1.1 in 2020-21, and about 0.3-0.4 in the 2022-2026 holdout. The decay is the expected shape for a backtested strategy, and showing it is the point.

Overstating the numbers would undercut that. Don't describe the strategies as profitable or proven: the holdout edge is small and not statistically significant.

## 10. Where to look in the repository

| To understand | Read |
|---|---|
| Data pipeline and its known limitations | `README.md` |
| What the audit of 23 December 2026 left to do | `docs/audit_2026-12-23.md` |
| The research plan and idea catalogue | `docs/research_ideas.md`, `docs/daily_ideas/README.md` |
| How an alpha is defined (none is registered now) | `src/veyra/research/alphas/base.py`; the old daily alphas: git tag `daily-alphas-final` |
| The test service for new daily alphas, its timing rules and factor tools | `docs/lab/README.md`, `docs/lab/open_close.md`, `src/veyra/lab/`, `src/veyra/research/factors.py`, `timing.py`, `opening.py` |
| How an alpha is evaluated | `src/veyra/research/evaluate.py`, `backtest.py`, `costs.py`, `risk.py` |
| How the intraday strategy is put together | `src/veyra/research/intraday/strategy.py`, `strategy_mvo.py` |
| Holdout sealing | `src/veyra/research/ph.py`, `panel.py` |
| Intraday research | `reports/intraday/summary.md`, `reports/intraday/finalists.md`; round 3: `docs/alpha_research/intraday3/summary_2012_2021.md`, `summary_second_batch.md`, `check_2022_2023.md`, `check2_2022_2023.md`, `book_2012_2023.md` |
| LLM experiments | `reports/intraday/jev_news.md` |
| Pseudo-holdout runs | `reports/pseudo_holdout_log.md`, `reports/pseudo_holdout/` |
| Holdout runs and how the 2022-26 data was built | `reports/holdout/holdout_log.md`, `reports/holdout/` (incl. `data_build.md`) |

## 11. Glossary

- **Alpha:** a rule that scores every stock each day; a high score should mean the stock outperforms its peers.
- **Sharpe ratio:** annualised return divided by annualised volatility. Gross is before trading costs, net is after. Above 1 is good for a market-neutral strategy after costs; above 2 in a backtest usually shrinks out of sample.
- **Market-neutral long/short:** equal dollars long and short, so the market's direction largely cancels out.
- **In-sample / pseudo-holdout / holdout:** the years used for building (2012-2019), a first untouched check (2020-21) and a final sealed test (2022-2026). Since the 2026-12-16 reset: in-sample 2012-2023 and a sealed holdout of 2024-2026.
- **t-statistic:** how many standard errors an average is from zero; below about 2 the result could plausibly be luck.
- **Point-in-time:** using only information that was public at that moment.
- **Turnover:** the share of the book traded each day; it drives costs.
- **Half-life (smoothing):** averaging a signal over recent days so the book trades less.
- **Composite / super-alpha:** an equal-weight blend of alphas that are near-duplicates of each other.
- **Basis point (bp):** 0.01%.
