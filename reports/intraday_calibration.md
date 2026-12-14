# Intraday pipeline calibration (in-sample 2012-2019)

Three published effects, re-run on our 5-minute bars with the event backtester (`veyra.research.intraday`). Per-trade numbers are per side traded; costs are the bar-based estimate (not yet calibrated to quotes):
half-spread x1 (bar estimate), impact 0.5 sigma sqrt($25,000 / ADV), fees 0.2 bp, auctions 1 bp.

## 1. End-of-day reversal

Signal: return from the previous close to 15:00; buy the bottom and sell the top of the members at 15:30 (entry at the 15:30-15:35 VWAP), exit at the closing auction. Paper (1993-2024): quintile long-short 3.55 bp/day value weighted, 5.81 equal weighted; loser decile +4.8 bp/day.

| test | trades | per day | gross bp | t | hit | cost bp | net bp | Sharpe gross | Sharpe net |
|---|---|---|---|---|---|---|---|---|---|
| ROD3 decile, SPY hedge | 398,285 | 198.0 | 1.19 | 9.2 | 0.514 | 6.10 | -4.91 | 3.25 | -13.31 |
| ROD3 decile, unhedged | 398,285 | 198.0 | 1.19 | 9.2 | 0.513 | 6.10 | -4.91 | 3.25 | -13.31 |
| ROD3 2%, SPY hedge | 79,660 | 39.6 | 2.15 | 7.9 | 0.513 | 7.26 | -5.11 | 2.80 | -6.61 |

## 2. Market intraday momentum (SPY)

1991 days. Slope of the 15:30-16:00 return on the previous-close-to-15:30 return: 0.0337 (t 5.6), R² 1.54%. Sign-timing strategy: 1.11 bp/day, hit rate 0.502, Sharpe 0.86 gross, 0.09 after 2 x 0.5 bp (always long: -0.42).

## 3. News drift vs no-news reversal

Signal: a 15-minute abnormal (vs SPY) move beyond 3 times its typical size, measured from the bucket before the session's first Benzinga article (at most 2 tickers) to two buckets after it, is followed; the session's first such move on a name with no article since the previous close is faded. SPY-hedged.

| test | trades | per day | gross bp | t | hit | cost bp | net bp | Sharpe gross | Sharpe net |
|---|---|---|---|---|---|---|---|---|---|
| news, z 3, exit 30 min | 5,273 | 2.6 | 0.86 | 0.6 | 0.482 | 10.39 | -9.52 | 0.14 | -1.48 |
| news, z 3, exit close | 5,273 | 2.6 | 1.68 | 1.5 | 0.469 | 7.07 | -5.38 | 0.14 | -0.46 |
| news, z 3, exit next_close | 5,268 | 2.6 | 1.34 | 1.0 | 0.478 | 7.07 | -5.72 | 0.08 | -0.34 |
| nonews, z 3, exit 30 min | 298,674 | 148.4 | 2.32 | 9.5 | 0.531 | 10.35 | -8.03 | 2.35 | -7.74 |
| nonews, z 3, exit close | 298,674 | 148.4 | 2.63 | 4.9 | 0.528 | 7.19 | -4.55 | 1.22 | -2.10 |
| nonews, z 3, exit next_close | 298,541 | 148.4 | 0.74 | 1.1 | 0.514 | 7.19 | -6.45 | 0.20 | -1.74 |

## By year (gross bp per trade)

| test | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|
| ROD3 decile, SPY hedge | 0.8 | 1.9 | 0.7 | 1.6 | 0.5 | 0.7 | 2.4 | 1.0 |
| ROD3 decile, unhedged | 0.8 | 1.9 | 0.7 | 1.6 | 0.5 | 0.7 | 2.4 | 1.0 |
| ROD3 2%, SPY hedge | 2.5 | 2.8 | 1.0 | 2.7 | 2.0 | 1.2 | 4.1 | 1.0 |
| news, z 3, exit 30 min | 1.3 | -6.5 | 9.2 | -12.7 | 4.7 | 6.0 | 2.7 | 1.9 |
| news, z 3, exit close | 5.1 | -2.5 | 1.2 | 2.0 | 13.4 | 4.5 | -6.2 | -9.5 |
| news, z 3, exit next_close | -2.0 | -1.0 | 4.6 | -2.0 | 12.0 | -0.5 | 2.2 | -5.1 |
| nonews, z 3, exit 30 min | 4.5 | 3.2 | 1.9 | 2.8 | 2.3 | 0.8 | 2.4 | 1.4 |
| nonews, z 3, exit close | 3.1 | 3.3 | 2.8 | 2.3 | 5.3 | 0.4 | 2.0 | 2.5 |
| nonews, z 3, exit next_close | 4.3 | 1.2 | 2.2 | -5.4 | 2.7 | -2.6 | 2.5 | 1.9 |

## Reading (updated 2026-12-13)

**What changed since the first version (2026-12-12)**
- **Clean VWAPs (bars v2).** Massive's minute VWAP falls outside the bar's own [low, high] on 0.4-10% of minute bars (SPY 2-4%), and the error leans against the day's move. Bucket VWAPs are now built from `bars.minute_price`, which uses the VWAP only when it is inside the range and (h + l + c) / 3 otherwise.
- **No-news filter is point in time.** It used to drop names with an article at *any* time in the session, including after the trade. It now looks only at articles up to the decision.

**Findings**
- **End-of-day reversal: reproduced, smaller than in the paper.**
  - The decile makes 1.19 bp per side (t 9.2) and is positive in every year; the 2% tails make 2.15 bp.
  - The paper reports 3.6-5.8 bp/day for quintiles over 1993-2024. Our gap is explained by the top-1000 universe, the 2012-2019 sample and entry at the 15:30-15:35 VWAP.
  - The hedged and unhedged rows are equal by construction: each day's book is balanced, so its SPY legs cancel.
- **Market intraday momentum: reproduced.** Slope t 5.6 and R² 1.5%, close to Gao et al.'s figure for SPY. The `eod` family finds it concentrated on large-move days (|SPY| ≥ 1% by 15:30): 6.3 bp gross, 4.7 bp net.
- **No-news reversal: real but small.** Since the look-ahead fix, fading a 3-sigma no-news move makes 2.3 bp at 30 minutes (t 9.5) and 2.6 bp to the close; before the fix it was 2.7 and 3.5. The `liq` family's conditional version, which fades overextended moves, makes 17-34 bp per trade.
- **News drift: not reproduced.** Neither this simple trigger nor the `news` family's full Jiang, Li & Wang-style replication (jump detection plus a ±10-minute article window) shows drift in the top 1000 from a one-bar-later entry. Earnings-morning setups do work (`news` family: 22 bp gross per trade).
- **Costs.**
  - Broad, unconditional versions earn 1-3 bp against 6-10 bp of modelled round-trip cost.
  - Conditioning (tails, overextension, event days) lifts gross per trade well above that.
  - The cost model is still bar-based: the quote calibration is pending.
