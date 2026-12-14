# Intraday lead-lag and information diffusion (family `leadlag`)

**Window:** in-sample 2012-2019 only. No 2020+ bars were read.
**Ideas:** J4 (ETF to stock catch-up), J11 (leader to follower), and the family-B relationship graphs run at intraday speed.
**Code:** `src/veyra/research/intraday/alphas/leadlag.py`, tests in `tests/test_ix_leadlag.py`. Scratch scripts are in the session scratchpad, `ix_leadlag/`.
**VWAP:** every backtest number below uses **clean VWAPs** (`eod.robust_vwap`; `leadlag.run_many(clean_vwap=True)` is now the default). Each batch was first run on the raw bars5 VWAP. The clean re-runs moved every headline number by at most 0.2 bp a trade (table at the end). The diagnostics (screens) used raw VWAPs; the backtests confirm them.

## Bottom line

Cross-stock information diffuses **within the day, but in small amounts**: 0.2-4 bp per event at 15 minutes to the close. Most of it is far below our 6-10 bp round-trip cost.

Two setups are worth keeping on the list. Neither is a standalone strategy yet:

1. **ETF shock, laggard catch-up, held to the close** (J4).
   - **Trigger:** between 10:00 and 11:30, the stock's own ETF moves more than 3 residual scales over 15 minutes, and the stock has made less than half of beta times that move.
   - **Trade:** buy or sell the laggard in the ETF's direction, hedge with its own ETF, and hold to the closing auction.
   - **Result:** 8.8 bp gross (t 4.3), 2.8 bp net, positive in 8/8 years.
   - **Caveat:** 42% of the trades fall on 61 market-shock days, which earn 15 bp. On ordinary days it is 4-6 bp gross, about zero net.
2. **Earnings-day peer catch-up** (J11).
   - **Trigger:** at 09:35, peers that reported before the open have moved more than 3 daily sigmas, and the stock has not followed.
   - **Result:** 3.8 bp gross to the close (t 4.5); 5.9 bp if the stock itself reports within 30 sessions; 9.7 bp held to the next close.
   - **Weaknesses:** net is negative at the open's spreads, and the effect decays from about 8 bp (2012) to about 0 (2019).

Peer shock propagation, large to small, and sparse 5-minute lead-lag are statistically real but economically nil at our latency: 0.2-0.7 bp a trade.

## Candidates (clean VWAP, $25k a trade, bar-based cost model)

| candidate | trades/day | gross bp | t | hit | cost bp | net bp | Sharpe gross | Sharpe net | yrs + | top-5% days share | capped | trials |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `j4_lag_1000_1130_xclose` ETF-shock laggard, to close | 11.3 | **8.77** | 4.3 | 0.538 | 5.93 | **+2.84** | 1.48 | 0.55 | 8/8 | 1.25 | 0.05 | 5 J4 variants (+1 threshold each for z_etf and follow, read off the diagnostic) |
| `j4_lag_1000_1130_x6` same, 30-minute exit | 11.3 | 3.45 | 5.9 | 0.530 | 7.97 | -4.52 | 1.89 | -3.09 | 7/8 | 1.12 | 0.05 | same |
| `j11_u4_z3_later_nextclose` earnings peers, follower reports later, to next close | 13.7 | 9.67 | 2.5 | 0.521 | 9.69 | -0.03 | 1.97 | -0.01 | 8/8 | 1.19 | 0.21 | 4 J11 variants, after a 7-graph x 4-time screen |
| `j11_u4_z3_later_close` same, to close | 13.7 | 5.85 | 3.9 | 0.514 | 9.69 | -3.84 | 1.89 | -1.24 | 7/8 | 1.26 | 0.21 | same |
| `j11_u4_z3_close` all peers of reporters, to close | 30.8 | 3.77 | 4.5 | 0.508 | 9.53 | -5.75 | 1.75 | -2.61 | 8/8 | 1.24 | 0.19 | same |

A top-5% share above 1 means the best 5% of days earn more than the whole sample, because the other days net out negative. Sharpe is from the daily P&L sum. t is clustered by day.

### Gross bp by year

| candidate | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|
| `j4_lag_1000_1130_xclose` | 6.7 | 11.2 | 9.1 | 12.9 | 4.0 | 12.7 | 9.5 | 1.9 |
| `j11_u4_z3_later_nextclose` | 19.4 | 11.5 | 7.5 | 5.0 | 16.2 | 7.9 | 13.3 | 1.7 |
| `j11_u4_z3_later_close` | 15.8 | 8.4 | 5.0 | 4.0 | 10.5 | 5.1 | 5.5 | -1.8 |
| `j11_u4_z3_close` | 7.9 | 7.3 | 4.5 | 4.7 | 2.9 | 2.0 | 2.8 | 0.1 |

### By liquidity group (gross bp, t)

| candidate | top 100 | 100-300 | 300-600 | 600+ |
|---|---|---|---|---|
| `j4_lag_1000_1130_xclose` | 5.4 (2.3) | 4.7 (0.9) | 11.9 (3.0) | 12.6 (2.6) |
| `j11_u4_z3_later_nextclose` | 5.6 (1.4) | 1.6 (-0.1) | 10.8 (0.9) | 13.0 (4.9) |
| `j11_u4_z3_close` | 2.2 (1.4) | 0.7 (2.1) | 5.0 (2.6) | 5.0 (4.1) |

### Definitions

**Common machinery (`leadlag.context`)**
- **Residual returns:**
  - Use 5-minute log returns (bucket 0 from the official open; for ETFs from their first trade).
  - Subtract beta times the return of the stock's **own ETF**: the one of 25 (SPY, QQQ, IWM, MDY, the sector SPDRs, IBB, XBI, SMH, KBE, KRE, OIH, XOP, ITB, XHB, XRT, IYR) whose 30-minute returns explain the most of the stock's over the **previous calendar year**.
  - Beta is the 30-minute slope from the same regression; 30-minute returns limit the Epps and stale-price bias.
  - Names without a previous year use SPY with beta 1.
- **Time-of-day scale:** the stock's RMS 5-minute residual over the previous 60 sessions, times the cross-sectional median shape of each bucket (past sessions only).
- **Stale-price guard:** a window's return needs trades in its last bucket and in the bucket before it starts. Entry is at the next bucket's VWAP, so a stale `close` at the signal cannot create P&L.
- **Hedging:** trades are hedged with their own ETF at their beta (`Spec(hedge="own")` in `run_many`).

**Candidates**
- **`etf_gap(L=3, z=0, k_lo=6, k_hi=23, z_etf=3, follow_max=0.5)`:**
  - **Trigger:** at the end of any bucket from 10:00 to 11:30, beta x ETF return over the last 15 minutes exceeds 3 residual scales, and the stock's raw return over the same window is below half of it in that direction.
  - **Trade:** in the ETF's direction. Exit `close` (auction) or after 6 buckets.
  - **Triggers per day:** a stock can trigger more than once a day. Keeping only the first trigger per stock-day gives 7.7 bp gross, 1.7 net (t 3.9).
- **`earnings_peer(("comp","txt10","tnic3","corr"), at=0, z_lead=3, max_follow=0.5[, later_only])`:**
  - **Reporters:** names with a Benzinga release that has `known_best` = d, timed before 09:30 or after the previous close (time-unknown releases kept).
  - **Lead:** for each graph, the weighted mean over j's reporting peers of their residual move from the previous close to 09:35, in daily sigmas. The lead is averaged over the graphs where j has reporting peers.
  - **Trade:** sign(lead) when |lead| > 3 and j's own move in that direction is below half the lead.
  - **Exclusions:** j must have no release of its own within ±1 session. `later_only`: j's own release is due within 30 sessions (dates are pre-announced).
  - **Graphs:** 10-K named competitors (both directions), 10-K business-text top-10 peers, TNIC-3, and top-10 252-day residual-correlation peers.

## What the diagnostics show

All forward returns are hedged with the stock's own ETF, from the next bucket's VWAP. t-statistics are clustered by day.

### ETF to stock catch-up (J4)

On a 1% random sample of every member-bucket (4.2M rows), the next 30 minutes' residual return loads on:
- the ETF's last-15-minute move: +0.54 bp per residual sigma;
- the stock's own move: -0.35 bp per sigma.

So an ETF lead exists alongside plain residual reversal, but at 0.3-0.6 bp per sigma.

| condition (L = 15 min) | events | gross 30 min | gross to close |
|---|---|---|---|
| plain gap above 4 sigma (mostly own-move reversal) | 241/day | 3.2 bp | |
| ETF move above 3 sigma, stock followed less than 50%, 10:00-11:30 | 11/day | 3.5 | 8.8 |
| same, 11:30-15:30 | about 45/day | 1.7 | 1.2 |
| same, 09:30-09:45 | 1.7/day | 22 (t 1.9; 2015 alone 78 bp; 4 of 8 years positive) | |
| same, after an FOMC statement (64 statements) | | 1-2 bp at 5-15 min, gone after | |

- **The open is not robust.** Its 20 bp mean comes from a handful of crash days (August 2015).
- **Execution-overlay value for the daily book is negligible.** Waiting 30 minutes whenever the gap is against the trade saves 1.0 bp on the 4.7% of trades where |gap| > 2, or **0.05 bp per trade** on average. Waiting until the close saves 0.09-0.30 bp per trade. That is not worth the complexity. This matches Huth and Abergel: the direction is right, but the size is not tradable.

### Earnings-day peer catch-up (J11)

Screened over 7 graphs at 09:35, 09:45, 10:00 and 10:30 (forward returns to the close):

| graph | slope on lead (bp per daily sigma, to close) | conditional mean when lead > 2 and laggard, 09:35 |
|---|---|---|
| 10-K competitors | 1.1 (t 6.5) | 4.3 bp (t 2.5) |
| residual correlation | 1.0 (t 8.6) | 4.1 (t 3.5) |
| TNIC-3 | 0.9 (t 6.6) | 3.8 (t 1.9) |
| 10-K text peers | 0.8 (t 7.7) | 3.3 (t 3.6) |
| news co-mention | 0.3 (t 2.7) | 1.7 (t 2.7) |
| supply chain | 0.2 | 0.5 |
| SIC | 0.1 | -0.1 |

- **Specific links matter.** As in family B, specific links (competitors, text) carry information; SIC does not.
- **Decay through the day.** The effect falls monotonically with the decision time: from 09:35 to 10:30 it roughly halves.
- **The peer's own early move reverses** (coefficient -1 to -5 bp per sigma). Laggards that moved *against* the reporters earn the most (7.9 bp at |lead| > 4).
- **Followers that report later earn 6.0 bp, against 2.2 bp for the rest.** This is the J11 hypothesis: investors learn about a firm's own coming results from its peers' releases.
- **Holding to the next close adds about 4 bp.** This is family B's earnings-day propagation, now starting at 09:35.

### What did not work (all on clean VWAPs where backtested)

| test | result |
|---|---|
| **Peer shock propagation:** a graph peer's 15-minute residual move above 3 sigma, followed by peers that have not moved (`shock_peer("txt10")`, exit 1 hour) | 597 trades a day, **0.47 bp** gross (t 8.7), -8.7 net. Diagnostic over 5 graphs: 0.2-0.8 bp at 15 minutes to the close for any shock size. Surprisingly, shocks *without* news propagate slightly more than shocks with news (likely unpriced industry moves the ETF misses). |
| **Large to small within an industry:** mean residual move of peers with at least 3x the ADV, while the stock is still (`leader_follower("tnic3")`, exit 1 hour) | 144 trades a day, **0.73 bp** gross (t 6.1), -9.0 net. The spread version (leaders minus own) is 1.7 bp at 30 minutes, almost all own reversal. SIC leaders give 0.1 bp. |
| **Sparse cross-sectional lead-lag** (Chinco, Clark-Joseph & Ye), 2013, 2016, 2019 | For each month, a screen over the previous 20 sessions of the lagged correlations of all ~1M pairs of residual 5-minute z-scores keeps up to 5 predictors per target with \|t\| > 4 (about 350-400 pairs, about 240 targets), applied out of sample in the next month. **Out-of-sample IC for the next 5 minutes: 0.016-0.030 (t 7-10), so the lead-lag is real.** At our latency (entry at the next bucket's VWAP) the IC is **0.002-0.003**, and the top-minus-bottom 1% of predictions differ by 0.2-0.4 bp. Not tradable without 1-minute or faster execution. |
| ETF gap at the open | see above: lumpy, 4/8 years |
| ETF gap after FOMC statements | 1-2 bp, gone after 15 minutes |
| Plain ETF gap \|z\| > 4 at any time | 3.2 bp gross at 241 trades a day: residual reversal, the calibration's no-news fade under another name |

## Look-ahead and other risks checked

- **Point in time:**
  - Betas and ETF choice come from the previous calendar year.
  - Residual scales use sessions before d.
  - Daily vol and ADV come from `costs.daily_risk` (through d-1).
  - Graphs are point in time (`relations.from_edges` `known` dates). Segments start at a panel row and are mapped to bar sessions by `searchsorted` on rows, so a segment never applies before its row.
  - The trigger uses closes up to bucket k; entry is at bucket k+1's VWAP.
- **Earnings:**
  - We condition only on "the firm has a release usable at today's open" plus its realised price move.
  - Release dates are announced in advance.
  - Time-unknown records (pre-2015) may include a few intraday releases. That only weakens the trigger, because the reporter's move by 09:35 is small; it is not look-ahead.
  - EPS values are not used.
- **Asynchronous trading:**
  - The windows require trades in both end buckets.
  - Fake lead-lag from a stale close cannot reach P&L, because entry is at the next bucket's VWAP.
  - The sparse screen shows how much of the 5-minute lead-lag disappears once the entry delay is honoured (IC 0.03 to 0.002).
- **VWAP bias:** re-run on clean VWAPs. The changes are at most 0.2 bp; for example, `j4_lag_1000_1130_xclose` went from 8.89 to 8.77 bp and `j11_u4_z3_close` from 3.81 to 3.77.
- **Concentration:**
  - `j4_lag_1000_1130_xclose` earns 15 bp on its 61 busiest days, which hold 42% of its trades. On days with 5-60 triggers it earns 4-4.5 bp (t about 2).
  - Both candidates have a top-5%-days share above 1.
  - Treat J4 as a **crisis-day conditional** trade, not a steady one.
- **Hedge mismatch on the close exit:** the stock exits at the official close, the ETF at its last 5-minute close. This is unbiased but adds noise.
- **Selection:**
  - 20 logged backtests: the 9 raw-VWAP runs of the J4 and J11 batches, their 9 clean re-runs, and 2 propagation tests.
  - About 50 diagnostic screens: J4 (3 windows x 5 horizons x time of day), J11 (7 graphs x 4 times x 2 thresholds), shocks (5 graphs), large to small (3 graphs x 2 windows), sparse (3 years), FOMC.
  - The J4 window (10:00-11:30), z_etf = 3 and follow < 0.5 were read off the diagnostic before backtesting, so they are in-sample choices.
- **Mismatch with the screens:** the `j4_lag_1000_1130_xclose` diagnostic gave 8.9 bp, the backtest 8.8.

## Next steps

- **Quotes (true spreads):**
  - Both candidates trade small and mid caps (300+ by ADV) at 10:00-11:30 or 09:35, where the bar-based spread is least reliable.
  - The 09:35 J11 entry pays 9.7 bp; a quote-based spread could change the verdict.
  - Test a later entry (10:00) for J11 with quotes: the lead keeps about 60% of its value.
- **LLM news classifier:**
  - Classify the reporter's release (beat or miss, guidance, industry-wide versus firm-specific) and the peer relation ("competitor wins share" versus "demand read-across").
  - The graphs cannot tell contagion from competition, so the signs mix.
  - Also classify intraday shocks as industry versus idiosyncratic: no-news shocks propagated more than news shocks, which suggests industry news without a firm tag.
- **Execution overlay for the daily book:**
  - **J4 is worth about 0.05-0.3 bp a trade. Not worth building.**
  - The J11 result says something else: family-B fast propagation alphas, such as `rx_comp_leadlag_1d`, can be **traded from 09:35 on earnings days**. Peers' pre-open releases are known by then, and holding from 09:35 to the next close earns about 10 bp gross on followers.
  - That is a timing improvement for the slow and fast relationship alphas on earnings days. Test it in the daily combiner rather than as a standalone intraday book.
- **Crisis-day J4:** condition explicitly on a market-wide shock (for example, SPY's 30-minute move in the top 2% of days, or a VIX jump) and trade laggards to the close. It is few days and lumpy, but it has a clear mechanism: index arbitrage and ETF-driven repricing reach small names late.
- **Sparse lead-lag:** only with 1-minute bars and minute-level execution (Chinco et al. use 1-minute returns and 30-minute windows). With our entry delay it is dead.

## Changes to shared modules I would want

- **`events.simulate`:**
  - **Per-trade hedge ETF.** A vector of hedge columns with betas, instead of one ticker per `Spec`. `leadlag._simulate` works around this with one `simulate` call per ETF (25 calls a year), which splits the per-bucket hedge netting by ETF.
  - **Return `trades` with the bucket of the exit,** so time-of-day breakdowns of exits are possible.
- **`features.ret5`:** bucket 0 is NaN for ETFs (`b.daily(p, p.open)` has no ETF opens). `leadlag.log_returns` uses the ETF's first trade instead.
- **A shared ETF-residual and time-of-day-scale helper** (`leadlag.context` / `assign_etf`, previous-year ETF choice and beta). Several families need residual intraday returns.
- **An `events.run_many`,** like `leadlag.run_many`: several variants sharing one pass over the years. It halves runtimes for batches.
- **Windows console:** `print` of polars tables fails under cp1252. Set `PYTHONIOENCODING=utf-8` in the run instructions, or reconfigure stdout in the package. One batch crashed after logging and had to be re-run without logging to recover its trade log.

## Raw VWAP vs clean VWAP (gross bp per trade)

| run | raw | clean |
|---|---|---|
| `j4_lag_1000_1130_xclose` | 8.89 | 8.77 |
| `j4_lag_1000_1130_x6` | 3.65 | 3.45 |
| `j4_lag_allday_x6` | 2.10 | 2.01 |
| `j4_lag_open_x6` | 20.45 | 21.92 |
| `j4_gap_z4_x6` | 3.09 | 3.17 |
| `j11_u4_z3_close` | 3.81 | 3.77 |
| `j11_u4_z3_later_close` | 5.88 | 5.85 |
| `j11_u4_z3_later_nextclose` | 9.69 | 9.67 |
| `j11_txt10_z2_close` | 3.34 | 3.32 |
