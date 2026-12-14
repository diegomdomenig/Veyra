# Intraday family "news": news- and earnings-driven price jumps (J2, J3, J8-news)

In-sample 2012-2019 only, 2,012 sessions. All per-trade figures are per side traded, SPY-hedged (beta 1), under the current bar-based cost model ($25k a trade). Code: `src/veyra/research/intraday/alphas/news.py`. Tests: `tests/test_ix_news.py`. Cached event tables and trade logs: `data/research/intraday/ix_news/`. Every backtest was logged with `events.log_run(family="news")`: **122 runs**, about 30 event sets times their exits.

## Results first

1. **The open of an earnings day is where the edge is.** The money is in the first 10 minutes of the reaction session (the session after an after-close release, or the session of a before-open release). The decision is at 09:40 and the entry at the 09:40-09:45 VWAP. Two legs:
   - **Big gap with heavy volume: follow it.** The abnormal move from the previous close to 09:40 is above 8 robust sigmas, and opening volume is above 6 times normal.
   - **Small gap that is already reversing: fade it.** The gap is below 4 sigmas, and the 09:30-09:40 move runs against the overnight gap.

   Together the two legs make about 5 trades a day at **22 bp gross to the close** (t 4.5), net +13.7 bp, and are positive in all 8 years. Twenty-seven neighbouring thresholds give 15-24 bp, all with 8 of 8 years positive.
2. **The Jiang-Li-Wang drift does not show up after 09:40 in our top-1000 sample.**
   - Intraday news jumps drift only 2-5 bp (t about 2).
   - Overnight news gaps do not drift at all once we enter at 09:40.
   - No-news jumps and gaps reverse by 2-5 bp, with high t, but that is less than half the cost.
3. **Article type matters more than jump size.**
   - Guidance news drifts.
   - Analyst-rating gaps slightly reverse.
   - "Reactive" articles (movers, intraday updates) carry no information.
   - A first article in more than 30 days drifts.

   But the subsets outside earnings are thin and less robust.
4. **Costs on event mornings are about twice the model's.**
   - The same-day Abdi-Ranaldo half-spread in the 09:30-10:00 half hour on earnings days is 8-9 bp. The model, built from the previous 21 sessions, gives 4.2-4.6 bp.
   - With entry spreads doubled, the earnings book still nets about +9 bp to the close and about +15 bp to the next close.

## Candidates

The entry is in bucket k+1 at its VWAP after a decision at the end of bucket k (09:40 unless stated). "Stress" re-runs with `spread_mult=2`, the event-day spread level we measured. Trials counts the logged runs in the candidate's family of event sets.

| # | candidate (exit) | trades/day | gross bp | t | hit | cost bp | net bp | stress net | Sharpe g / n | yrs + | top-5% days | capped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | **Earnings open book** (close) | 5.25 | **21.9** | 4.5 | 0.533 | 8.2 | **13.7** | ~9 | 2.29 / 1.46 | 8/8 | 1.02 | 1.2% |
| A | Earnings open book (next close) | 5.25 | 28.1 | 4.0 | 0.534 | 8.2 | 19.9 | ~15 | 2.34 / 1.68 | 8/8 | 1.00 | 1.2% |
| A | Earnings open book (60 min) | 5.25 | 16.6 | 4.9 | 0.533 | 11.2 | 5.4 | ~0 | 2.66 / 0.89 | 8/8 | 0.91 | 1.2% |
| A1 | big-gap leg alone (close) | 2.91 | 19.1 | 3.9 | 0.526 | 8.5 | 10.6 | 5.3 | 1.37 / 0.76 | 8/8 | 1.57 | 0.0% |
| A1 | big-gap leg alone (next close) | 2.91 | 26.3 | 3.9 | 0.537 | 8.5 | 17.8 | 12.5 | 1.55 / 1.05 | 8/8 | 1.40 | 0.0% |
| A2 | small-gap reversal leg alone (close) | 2.34 | 25.4 | 3.4 | 0.541 | 8.2 | 17.2 | ~13 | 2.07 / 1.42 | 8/8 | 1.19 | 2.7% |
| B | Earnings 2-4 sigma gap fade, 10:00 decision (close) | 2.67 | 14.9 | 3.7 | 0.528 | 5.5 | 9.4 | 7.5 | 1.51 / 0.96 | 7/8 | 1.55 | 1.8% |
| C | Novel-news gap follow (close) | 1.64 | 16.8 | 3.8 | 0.515 | 9.1 | 7.7 | 2.3 | 1.51 / 0.69 | 7/8 | 1.46 | 6.0% |
| D | Guidance-news gap follow (next close) | 2.69 | 16.1 | 2.1 | 0.516 | 8.2 | 7.9 | n/a | 1.05 / 0.52 | 8/8 | 2.00 | 1.1% |

How to read the table:
- **Top-5% days** is the best 5% of days' share of total gross P&L. About 1 is normal for sparse event books with a Sharpe near 2: the rest of the days net to about zero.
- **Earnings open book trades:** the best 1% of trades contribute 54% of P&L. The 1/99% winsorised mean equals the raw mean (22.1 vs 21.9 bp) and the median trade is +18 bp, so a few outliers do not drive it.
- **Stress net for the whole book** is estimated from its legs' stress runs: the A1 and B runs added 4.9-5.3 bp of entry cost.

### Definitions

**A. Earnings open book** (`news.earnings_open_book(news.opens_with_context())`, verified through `events.run`)
- **Universe:** member-sessions that are an earnings reaction session (`earnings_releases`).
  - The release time is Benzinga's from 2015. Before 2015, or when Benzinga's time is missing, it is the SEC 8-K item 2.02 acceptance time; otherwise Benzinga's time. Releases with no time are dropped.
  - Before 09:30 on a session day means that session ("bmo"). After the close, or on a non-session day, means the next session ("amc"). Releases during market hours are excluded.
- **Opening move `g`:** the abnormal log return from the previous official close to the 09:40 bar close:
  - the stock goes through the official open (`r_on`);
  - minus beta times SPY, with beta from the previous 20 sessions of 5-minute returns;
  - `g_on` is the part up to the official open.
- **`zg`:** `g` over 1.4826 times the median absolute `g` of the previous 60 sessions.
- **`vs_open`:** volume in 09:30-09:40 over its mean of the previous 20 sessions.
- **Legs:**
  - **A1 "big":** |zg| > 8 and vs_open > 6. Side = sign(g).
  - **A2 "small_rev":** |zg| < 4 and sign(g − g_on) = −sign(g). Side = −sign(g).
- **Execution:** decision at 09:40, entry at the 09:40-09:45 VWAP, exit at the closing auction or the next close.
- **Balance:** 53% of trades are shorts, 47% longs. Both sides are positive (+24 bp and +20 bp to the close).
- **Trials:** 54 logged runs over the earnings event sets.
  - Thresholds were read off bins of |zg| (1, 2, 4, 8, 16) and vs_open (2/3, 5/6, 10/12, 20).
  - Neighbourhood: big ∈ {6, 8, 10} × vol ∈ {4, 6, 8} × small ∈ {3, 4, 5}, all 27 points. They give 15.1-23.8 bp to the close (t 3.1-4.6), with 8 of 8 years positive and a worst year of +5.7 bp.

**B.** Earnings reaction session, 2 < |zg| < 4, fade the gap. Decision at 10:00 (entry at the 10:00-10:05 VWAP), using only information up to 09:40. It is simpler than A2 and keeps its edge with a later entry: 16.7 bp at 09:40, 18.4 bp at 09:45, 14.9 bp at 10:00. Code: `cand_sets` in the scratch scripts; the same filter applied to `opens_with_context()`.

**C. Novel-news gap** (`news.novel_news_gap`)
- **Selection:** no earnings that session; an article tradable at the open whose first article is the first on the stock in more than 30 days; |zg| > 2. Follow the gap.
- **Concentration:** the edge is almost all in shorts (+31 bp vs +4 bp for longs) and in the 600+ liquidity group. 2012 was negative.

**D. Guidance gap** (`news.guidance_gap`): no earnings that session, a Benzinga guidance-channel article before 09:35, and |zg| > 2. Follow the gap. Only the short side works (+34 bp vs −1 bp), and the best 1% of trades make up 99% of P&L. **This one is weak.**

### Robustness of A (earnings open book, exit at the close)

| breakdown | gross bp to close (t) |
|---|---|
| top 100 by ADV | 24.9 (4.7) |
| 100-300 | 26.1 (3.5) |
| 300-600 | 14.7 (2.6) |
| 600-1000 | 24.3 (2.2) |
| before-open releases | 23.3 (3.8) |
| after-close releases | 20.4 (2.7) |
| by year, 2012-2019 | 25.4, 19.8, 16.0, 35.7, 30.8, 19.7, 16.7, 12.3 |

- **Decay:** the last two years are the weakest, at 16.7 and 12.3 bp gross and 7.8 and 4.0 bp net.
- **Capacity:** only 1.2% of trades exceed 10% of the entry bucket's dollar volume at $25k.
- **Entry latency:**
  - The big-gap continuation is front-loaded. To the close it is 19.1 bp from the 09:40 decision, 12.3 bp from 09:45 and 6.9 bp from 10:00. It needs fast execution right after 09:40.
  - The reversal legs (A2, B) are not front-loaded.

## What the Jiang-Li-Wang replication found

**Jump detection** (`jump_panel`):
- Abnormal 5-minute returns: stock minus beta times SPY.
- Divided by a time-of-day shape: the cross-sectional median of |abnormal return| per bucket, previous 60 sessions.
- Divided by a local bipower volatility: the previous 5 sessions, Lee-Mykland's K of about 2-5 sessions at 5 minutes.
- Threshold |z| > 4.07, the Lee-Mykland 1% critical value for the maximum of 78 returns. That gives about 250 jumps a day: 5-minute returns are fat-tailed.

**News tag:** a Benzinga article on the stock published from 10 minutes before the jump bucket to 5 minutes after it. The decision is at max(jump bucket, article bucket + 1), so there is always at least one bucket of latency.

| set (all hours; overnight = the open) | trades/day | 30 min | close | next close | close +5 days | net (close) |
|---|---|---|---|---|---|---|
| Intraday news jump, \|z\|>4.07, follow | 9.2 | 2.4 (t 2.0) | 4.3 (1.9) | 2.6 (1.3) | 5.1 (1.9) | −2.1 |
| Intraday news jump, \|z\|>6, follow | 4.6 | 3.8 (1.8) | 3.4 (0.4) | 4.5 (0.8) | 2.0 (0.4) | −2.9 |
| Intraday no-news jump, \|z\|>4.07, fade | 59.1 | 2.5 (10.3) | 2.3 (5.2) | 1.8 (2.8) | −0.3 | −3.8 |
| Intraday no-news jump, \|z\|>6, fade | 6.8 | 1.5 (2.2) | −0.5 | 0.9 | −3.1 | −6.8 |
| Overnight news gap, \|zg\|>2 (no earnings), follow from 09:40 | 22.2 | −0.5 (−0.8) | 1.6 (0.5) | 1.8 (−0.2) | 3.7 (0.5) | −6.5 |
| Overnight news gap, \|zg\|>4, follow | 7.6 | −0.3 | 4.2 (0.4) | 1.1 | 6.7 | −4.5 |
| Overnight no-news gap, \|zg\|>2, fade | 64.7 | 2.0 (4.5) | 2.4 (3.5) | 1.0 (2.2) | 1.5 (1.5) | −5.8 |
| Overnight no-news gap, \|zg\|>4, fade | 7.5 | 4.4 (3.5) | 2.7 (1.9) | −4.3 | −5.5 | −5.9 |
| Earnings gap (all), follow | 14.1 | 2.0 (2.0) | 0.1 (0.5) | 1.8 (0.6) | 3.1 (0.8) | −7.6 |

(The 60- and 90-minute exits of the overnight sets are in the run log.)

What this shows:
- After a 09:40 entry, the overnight news move is already in the price on average.
- Intraday, Benzinga lags the wires, and a third of the articles in a jump window are "reactive", written about the move itself. That dilutes the news tag.

**Conditioning on the intraday news jumps (30 min / close):**
- **Category:**
  - Guidance articles: +17 bp / +29 bp (t 3.4 / 2.7, n 702).
  - Earnings, M&A, FDA and analyst articles: about 0.
  - Reactive articles: +2 to +4 bp.
  - Defined as "any guidance article in the window" and run as a strategy (C4), the guidance edge fell to 5.7 bp (t 2.3), and 3 of 8 years were negative.
- **Novelty:** a window whose first article is 7-30 days after the previous one: +16 bp to the close (t 3.4). Other novelty bins were about 0.
- **Time of day:** 10:30-11:30 is best (+8.7 bp / +13.8 bp). Other hours are about 0.
- **Volume surprise, size and market state:** no monotone pattern.
- **Non-reactive versus reactive news:** +24 bp vs −5 bp over 5 days (t 2.8). This is the most useful hint for a classifier.

**Conditioning on earnings sessions** (follow-the-gap trades):
- **Gap size decides the sign.** For |zg| 2-4 the gap reverses: −16.7 bp to the close (t −3.5). For |zg| > 8 it continues: +12.7 bp to the close and +20 bp to the next close (t 3.2-3.4), and for |zg| > 16 +22 bp to the close.
- **Opening volume surprise above 10:** continuation (+13 to +22 bp to the close).
- **EPS and revenue surprise** (Benzinga table):
  - A 2-4 sigma gap that goes against both surprises reverses most: +30 bp for the fade (t 3.1, n 1,022).
  - Big gaps continue when the surprises agree or are mixed (+16 bp / +30 bp), not when the gap goes against both (+3 bp).
- **Guidance**, read from headlines by a rule-based parser (`headline_signs`):
  - Its sign explains the gap: mean 09:40 gap +243 bp when guidance is above consensus, −254 bp when below.
  - It adds little after 09:40.
  - The parser finds guidance vs consensus in 30% of earnings sessions. Its EPS sign matches Benzinga's table 92% of the time.
- **Before-open vs after-close:**
  - Big-gap continuation is stronger for before-open reports (to the close +29 bp vs +11 bp; to the next close +48 bp vs +9 bp).
  - Small-gap reversal is stronger for after-close reports (+35 bp vs +18 bp).
- **Market state:** big-gap continuation is strongest in calm markets (SPY 20-day volatility below 10%: +18.5 bp at 60 minutes vs +6 bp above 15%).
- **Stock size:** every liquidity group is positive. The top 100 is the weakest for the gap-fade, at +4 bp.

## What did not work

- **The Jiang-Li-Wang news drift in its plain form:** intraday news jumps, at any threshold, and overnight news gaps entered at 09:40.
  - Gross is 0-5 bp with t ≤ 2. Net is negative.
  - The multi-day exits (to 5 days) are noisy: 5 bp at t 1.9.
- **Fading no-news jumps and gaps:**
  - Robust (t 10, 8 of 8 years) but small: 2-4 bp against 6-11 bp of cost.
  - It peaks in the first hour (+5.2 bp at 30 minutes) and when the jump extends a run (+5.0 bp).
  - It is an execution overlay at best: buy the daily book's names on no-news down-jumps.
- **Unconditional earnings gap following:** 0-2 bp. Gap size and volume decide everything.
- **Intraday guidance-jump strategy (C4)** and the guidance gap (D): driven by 2018-2019 and by shorts.
- **Analyst-rating gaps:** −2 bp at 30 minutes, a small reversal, not tradable.
- **Bigger jumps (|z|>6):** no better than |z|>4.07. Big no-news jumps no longer reverse; they are probably undetected news.
- **Stand-alone surprise or headline signs after 09:40:** they explain the gap but add little drift beyond the gap-size rule.

## Look-ahead and other risks checked

- **News:**
  - Only `published` is used, with at least one 5-minute bucket of latency.
  - Articles in the session's last bucket roll to the next open.
  - For no-news fades, "no news" uses only articles published up to the decision. An article published just after the jump is not used to exclude it; using it would be look-ahead.
- **Prices:**
  - `g` and `vs_open` use bars up to 09:40. The official open is known after 09:30.
  - Scales, betas, ADV ranks and volume norms come from previous sessions only.
  - The entry is the next bucket's VWAP, so there is no shared print with the signal bar. Exits use the official close.
  - The event backtester itself was re-run on candidate A (`events.run`) and matches the custom multi-exit runner exactly.
- **Earnings timing:**
  - Benzinga times before 2015 are unreliable, so the SEC 8-K acceptance time is used, as in the `known_best` logic.
  - Benzinga's surprise values were edited in bulk after the fact. Candidate A uses only the release time, prices and volume; the surprise splits are diagnostics.
- **Costs** are understated on event mornings by about 2x for spreads. Shown as "stress". Borrow costs for shorts are not modelled; about half of A's trades are shorts, and earnings-day shorts in top-1000 names are usually borrowable.
- **Multiple testing:** 122 logged runs, plus about 60 slice tables over about 12 conditioning variables on the trade logs.
  - Candidate A was chosen after looking at gap-size and volume bins.
  - The 27-point neighbourhood grid and the 8 of 8 positive years make it unlikely to be a fluke.
  - It still needs the 2020-2021 pseudo-holdout before anyone believes it.
- **Decay:** A's gross per trade falls from 25-36 bp (2012-2016) to 12-17 bp (2018-2019).

## The news-event table and an LLM classifier

`news.news_event_table(arts, dates, early, ids, open_bucket=1, latency=1)` returns one row per (security, session, decision bucket) with:
- the article ids (`art_ids`);
- the category bit mask from Benzinga channels;
- `source` (non-reactive), `min_tickers`, `max_body`, `headline_only`;
- novelty (`gap_days`);
- `tokens`.

Classifier outputs (buy/sell probability, materiality, surprise) would attach by article id and aggregate per row. Cached per year in `data/research/intraday/ix_news/news_<year>.parquet`.

**Counts**, as article-stock links in member names, 2012-2019:

| year | events | open events | article links | headline + teaser tokens |
|---|---|---|---|---|
| 2012 | 76,303 | 33,423 | 107,672 | 1.7M |
| 2013 | 70,522 | 33,655 | 99,943 | 1.7M |
| 2014 | 85,932 | 40,583 | 122,115 | 2.1M |
| 2015 | 70,206 | 31,922 | 99,906 | 1.7M |
| 2016 | 80,545 | 33,529 | 114,888 | 2.0M |
| 2017 | 69,003 | 32,407 | 96,682 | 1.8M |
| 2018 | 75,887 | 32,552 | 103,409 | 2.2M |
| 2019 | 76,508 | 32,245 | 107,648 | 2.2M |

**Token budget.** Measured headline plus teaser is only 16-21 tokens per article: about half the teasers are empty or short. At the planned 100-150 tokens per article with instructions and metadata, classifying everything costs about 10-16M tokens a year, about 100M for 2012-2019.

**Subsets that would benefit most**, in order:
1. **Non-earnings news gaps** (|zg| > 2 at the open): 4,600-6,600 events a year, about 11-15k articles, about 1.7M tokens a year at 150 tokens.
   - Today the average drift is zero, but the category splits go both ways: guidance and novel news drift, analyst news reverses.
   - Materiality and direction from text could separate new fundamental information from noise. This is the biggest upside.
2. **Earnings reaction sessions:** 1,900-3,800 a year (about 3,700 since 2015), about 13k articles, about 2M tokens a year.
   - Use it to extract guidance against consensus for all events (the regex covers 30%), plus call highlights, so we know when the gap "agrees with the content".
   - That should sharpen both legs of A, especially the 2-8 sigma middle, where A takes no position today.
3. **Intraday news jumps:** 2,000-2,600 a year, about 2,500 articles, about 0.4M tokens a year.
   - Use it to separate the causal article from "reactive" coverage of the move: non-reactive news drifted +24 bp over 5 days, against −5 bp.
   - Cheap, and the most direct test of Jiang-Li-Wang.

Headlines are formulaic enough that the rule-based `headline_signs` already reads EPS, revenue and guidance against consensus. An LLM is needed for non-numeric news (M&A terms, FDA, contracts, management) and for tone.

## Next steps

- **Quotes, first:**
  - Measure true spreads at 09:35-10:00 on earnings mornings for the names in A. Our same-day bar estimate says about 2x normal.
  - Decide the entry: 09:40 VWAP vs a limit order vs waiting to 09:45-10:00 (A2 and B survive delay; A1 does not).
- **Pseudo-holdout:** A (and B) on 2020-2021 as finalists.
- **Extensions of A:**
  - the 2-8 sigma middle, using LLM guidance and tone;
  - next-day holding (A's edge grows to 28 bp at the next close);
  - releases during market hours, via the intraday jump detector.
- **Execution overlay for the daily book:**
  - Delay buys in names with no-news down-jumps and gaps by 30 minutes (2-5 bp).
  - Avoid trading against a big earnings gap at the open.
- **LLM classifier** on subsets 1-3 above, then re-run C, D and the intraday news jumps conditioned on materiality and direction.

## Changes to shared modules I would want

- **`events`:**
  - Native multi-day exits ("close+N"). I add market-adjusted daily returns after the next close in `news._extend`.
  - A per-trade cost multiplier for event days.
- **`costs`:** an event-day spread uplift. The 21-session Abdi-Ranaldo level understates earnings-morning spreads by about 2x. A same-session estimate from minute bars before the decision is possible: `ar_num` and `ar_n` exist per half hour, but they are only complete at the half hour's end.
- **`features`:** promote `jump_panel` and the robust `open_moves` scale into a shared, time-of-day-robust jump statistic. `slot_profile`'s per-stock RMS is inflated by past jumps.
- **`bars`:** ETF column indices differ by year. I once indexed the previous year's SPY with the current year's index. A `Bars.etf_col("SPY")` accessor, or a shared helper that aligns the previous year, would prevent that.
