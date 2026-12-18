# r2_fs29_cover_vs_bs_gap

-ln(cover-page count / balance-sheet count) of the same 10-Q/10-K (split-adjusted; NaN if |X| > 0.25 or the firm's median |X| over its previous 8 filings exceeds 5%), held 42 sessions from the filing; names outside at 0.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.41 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 142% / 15% / 44% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.58 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.91 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / -0.87% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.23 |
| residual Sharpe after momentum and reversal | 0.49 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.39 |
| rank IC x 100 | -0.04 | 0.05 |
| IC t-stat | -0.58 | 0.62 |
| P&L t-stat, gross, unsmoothed | 0.91 | 0.67 |
| Sharpe, gross, best-net half-life | 0.08 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.14 |
| best-net half-life | 20 | 40 |
| style R² | 0.50 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.49** | -0.22 | 0.01 | 0.18 |
| unsmoothed (h0) | 0.30 | 0.49 | -0.22 | 0.01 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.05 | -0.35 | 0.04 | 0.02 | -0.16 | -0.51 | 0.02 | -0.41 | 0.06 | 0.35 | 0.39 | 0.43 | 0.37 | -0.35 | 0.50 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 0.30 | -1.47% | 1.93% | 15.4% |
| 2 | -0.49 | 0.16 | -1.11% | 1.23% | 9.8% |
| 5 | -0.36 | 0.14 | -0.77% | 0.83% | 6.6% |
| 10 | -0.28 | 0.11 | -0.59% | 0.58% | 4.6% |
| 20 | -0.24 | 0.08 | -0.51% | 0.44% | 3.5% |
| 40 | -0.25 | 0.03 | -0.56% | 0.37% | 2.9% |
| 60 | -0.27 | -0.02 | -0.64% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.05 | -0.07 | -0.09 | -0.08 | -0.07 | -0.06 | -0.06 | -0.06 | -0.04 | -0.05 | -0.02 | -0.02 | -0.03 | -0.01 | -0.01 | -0.02 | -0.02 | -0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 0.57 | -0.54 | 0.57 | -0.54 | 0.39 | -0.03 |
| 2013 | -0.03 | 0.07 | -1.03 | 0.07 | -1.03 | 0.05 | -0.44 |
| 2014 | -0.09 | -0.65 | -1.72 | -0.65 | -1.72 | -0.08 | -0.46 |
| 2015 | -0.28 | 0.63 | -0.16 | 0.63 | -0.16 | -0.68 | -0.98 |
| 2016 | 0.22 | 1.25 | 0.28 | 1.25 | 0.28 | 1.74 | 1.41 |
| 2017 | -0.15 | -0.40 | -1.63 | -0.40 | -1.63 | -1.11 | -1.51 |
| 2018 | 0.09 | 0.34 | -0.68 | 0.34 | -0.68 | 0.01 | -0.35 |
| 2019 | -0.10 | 0.07 | -0.85 | 0.07 | -0.85 | 0.16 | -0.15 |
| 2020 | -0.35 | -0.49 | -1.22 | -0.49 | -1.22 | -1.05 | -1.29 |
| 2021 | 0.42 | 1.37 | 0.62 | 1.37 | 0.62 | 1.61 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: 142% of the gross P&L (15% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.95% against 0.72%).
- Against the market: long side 1.34% a year (Sharpe 0.78), short side -0.63% (Sharpe -0.30; positive = its names lagged the market); long share 190%. Raw: long 9.20%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 0.55% | 0.41 | 0.34 |
| mid | -23% | -0.16% | -0.11 | 0.34 |
| high | 45% | 0.32% | 0.27 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.127% | -17.7% | 1493 |
| BLI@2004-01-02 | BIG | -0.114% | -16.0% | 1680 |
| LE@2014-04-07 | LE | 0.101% | 14.1% | 1055 |
| PLCE@2004-01-02 | PLCE | 0.100% | 13.9% | 1649 |
| LAKE@2004-01-02 | LAKE | 0.096% | 13.4% | 258 |
| AVAV@2007-01-23 | AVAV | 0.095% | 13.3% | 1664 |
| FLEX@2004-01-02 | FLEX | 0.084% | 11.8% | 1677 |
| DBRN@2004-01-02 | ASNA | 0.083% | 11.6% | 854 |
| MU@2004-01-02 | MU | -0.081% | -11.3% | 1676 |
| SMTC@2004-01-02 | SMTC | 0.078% | 11.0% | 1687 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01185 | 72.5% | -0.8595% | -12.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00569 | 134.8% | -0.7669% | -10.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00335 | 199.7% | 0.6691% | 9.4% |  |
| 2015-10-14 | BOFI@2005-03-15 | BOFI | -0.01892 | -30.2% | 0.5711% | 8.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00199 | 281.1% | -0.5593% | -7.8% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | -0.01242 | 42.6% | -0.5289% | -7.4% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.01097 | 45.4% | -0.4980% | -7.0% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.00841 | 57.2% | 0.4809% | 6.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00416 | 114.4% | -0.4756% | -6.6% |  |
| 2013-01-31 | LQDT@2006-02-23 | LQDT | -0.01962 | -22.4% | 0.4395% | 6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.12 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **9,690**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
