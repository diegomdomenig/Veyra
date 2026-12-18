# r2_fs29_cover_vs_bs_gap__lag1

The main score delayed one more session (timing robustness).

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 131% / 15% / 57% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.71 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / -0.86% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.17 |
| residual Sharpe after momentum and reversal | 0.44 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.32 |
| rank IC x 100 | -0.05 | 0.05 |
| IC t-stat | -0.71 | 0.63 |
| P&L t-stat, gross, unsmoothed | 0.83 | 0.53 |
| Sharpe, gross, best-net half-life | 0.09 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.14 |
| best-net half-life | 20 | 40 |
| style R² | 0.50 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.44** | -0.22 | 0.02 | 0.17 |
| unsmoothed (h0) | 0.26 | 0.44 | -0.22 | 0.02 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.05 | -0.35 | 0.04 | 0.02 | -0.16 | -0.51 | 0.02 | -0.41 | 0.06 | 0.35 | 0.39 | 0.43 | 0.37 | -0.35 | 0.50 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | 0.26 | -1.55% | 1.93% | 15.3% |
| 2 | -0.51 | 0.13 | -1.18% | 1.23% | 9.8% |
| 5 | -0.37 | 0.14 | -0.79% | 0.83% | 6.6% |
| 10 | -0.28 | 0.11 | -0.60% | 0.58% | 4.6% |
| 20 | -0.24 | 0.09 | -0.51% | 0.44% | 3.5% |
| 40 | -0.24 | 0.03 | -0.54% | 0.37% | 2.9% |
| 60 | -0.26 | -0.01 | -0.62% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.07 | -0.09 | -0.08 | -0.07 | -0.07 | -0.06 | -0.06 | -0.05 | -0.05 | -0.03 | -0.02 | -0.04 | -0.02 | -0.01 | -0.02 | -0.02 | -0.00 | 0.01 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 0.94 | -0.11 | 0.94 | -0.11 | 0.39 | -0.03 |
| 2013 | -0.08 | -0.31 | -1.50 | -0.31 | -1.50 | 0.04 | -0.44 |
| 2014 | -0.13 | -1.05 | -2.15 | -1.05 | -2.15 | -0.07 | -0.45 |
| 2015 | -0.35 | -0.01 | -0.82 | -0.01 | -0.82 | -0.70 | -1.00 |
| 2016 | 0.19 | 1.43 | 0.57 | 1.43 | 0.57 | 1.77 | 1.43 |
| 2017 | -0.19 | -0.48 | -1.68 | -0.48 | -1.68 | -1.09 | -1.49 |
| 2018 | 0.11 | -0.13 | -1.07 | -0.13 | -1.07 | 0.02 | -0.34 |
| 2019 | -0.08 | 0.20 | -0.72 | 0.20 | -0.72 | 0.20 | -0.10 |
| 2020 | -0.35 | -0.18 | -0.91 | -0.18 | -0.91 | -1.04 | -1.28 |
| 2021 | 0.51 | 1.61 | 0.85 | 1.61 | 0.85 | 1.57 | 1.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: 131% of the gross P&L (15% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.83% against 0.63%).
- Against the market: long side 1.35% a year (Sharpe 0.78), short side -0.73% (Sharpe -0.35; positive = its names lagged the market); long share 218%. Raw: long 9.21%, short -8.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.45% | 0.32 | 0.34 |
| mid | -27% | -0.17% | -0.11 | 0.34 |
| high | 55% | 0.34% | 0.28 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLI@2004-01-02 | BIG | -0.109% | -17.3% | 1680 |
| LE@2014-04-07 | LE | 0.102% | 16.3% | 1054 |
| LAKE@2004-01-02 | LAKE | 0.099% | 15.7% | 257 |
| PLCE@2004-01-02 | PLCE | 0.099% | 15.7% | 1648 |
| GME@2004-01-02 | GME | -0.095% | -15.2% | 1494 |
| AVAV@2007-01-23 | AVAV | 0.095% | 15.2% | 1664 |
| CRUS@2004-01-02 | CRUS | 0.086% | 13.7% | 378 |
| SYNA@2004-01-02 | SYNA | -0.085% | -13.4% | 1678 |
| URI@2004-01-02 | URI | 0.083% | 13.3% | 1638 |
| ZOLT@2004-01-02 |  | 0.083% | 13.2% | 365 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01212 | 72.5% | -0.8791% | -14.0% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.01788 | 38.4% | 0.6873% | 10.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00309 | 199.7% | 0.6168% | 9.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00529 | 114.4% | -0.6048% | -9.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00448 | 134.8% | -0.6039% | -9.6% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.01329 | 45.4% | -0.6030% | -9.6% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | -0.01284 | 42.6% | -0.5472% | -8.7% |  |
| 2015-10-14 | BOFI@2005-03-15 | BOFI | -0.01765 | -30.2% | 0.5329% | 8.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00173 | 281.1% | -0.4851% | -7.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00671 | 67.9% | -0.4552% | -7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.10 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **10,502**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
