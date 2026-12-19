# r2_fc32_cash_confirmation__ctrl_c

Control on the main's book: c = clip(SUR(cfo_q / A1), +-3) / 3 alone, held 60 sessions from the 10-Q.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -78% / 12% / -10% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 2.36 |
| IC t-stat (Newey-West, 10 lags) | 6.53 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 6.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.48 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.61 | 0.48 |
| residual Sharpe after momentum and reversal | 0.49 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.58 |
| rank IC x 100 | 0.42 | 0.42 |
| IC t-stat | 6.53 | 6.48 |
| P&L t-stat, gross, unsmoothed | 1.87 | 1.49 |
| Sharpe, gross, best-net half-life | 0.47 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.61 | **0.49** | 0.16 | -0.00 | 0.26 |
| unsmoothed (h0) | 0.61 | 0.49 | 0.16 | -0.00 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.13 | 0.01 | -0.01 | -0.01 | -0.11 | 0.51 | 0.02 | 0.16 | 0.11 | -0.17 | -0.20 | -0.03 | -0.13 | 0.27 | 0.34 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.61 | -0.41% | 1.03% | 8.1% |
| 2 | -0.40 | 0.28 | -0.57% | 0.71% | 5.7% |
| 5 | -0.34 | 0.24 | -0.48% | 0.57% | 4.5% |
| 10 | -0.22 | 0.29 | -0.31% | 0.48% | 3.8% |
| 20 | -0.06 | 0.40 | -0.09% | 0.42% | 3.4% |
| 40 | 0.05 | 0.47 | 0.08% | 0.38% | 3.0% |
| 60 | 0.08 | 0.47 | 0.12% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.34 | 0.31 | 0.30 | 0.30 | 0.28 | 0.27 | 0.28 | 0.28 | 0.29 | 0.29 | 0.27 | 0.28 | 0.28 | 0.28 | 0.28 | 0.28 | 0.27 | 0.27 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 1.87 | 0.94 | 1.87 | 0.94 | 2.61 | 2.21 |
| 2013 | 0.24 | -0.35 | -1.76 | -0.35 | -1.76 | 0.61 | 0.05 |
| 2014 | 0.55 | 1.81 | 0.63 | 1.81 | 0.63 | 0.72 | 0.18 |
| 2015 | 0.81 | 2.19 | 1.16 | 2.19 | 1.16 | 1.63 | 1.22 |
| 2016 | 0.48 | 0.42 | -0.61 | 0.42 | -0.61 | -0.23 | -0.66 |
| 2017 | 0.68 | 0.80 | -0.27 | 0.80 | -0.27 | 0.46 | 0.09 |
| 2018 | 0.54 | 2.08 | 1.00 | 2.08 | 1.00 | 1.56 | 1.12 |
| 2019 | -0.16 | -1.22 | -2.33 | -1.22 | -2.33 | -1.91 | -2.35 |
| 2020 | -0.12 | -1.86 | -2.39 | -1.86 | -2.39 | -1.55 | -1.82 |
| 2021 | 0.72 | 2.79 | 1.90 | 2.79 | 1.90 | 2.17 | 1.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.61

- Top 1% of name-days: -78% of the gross P&L (12% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 0.98% against 0.86%).
- Against the market: long side 0.53% a year (Sharpe 0.50), short side 0.33% (Sharpe 0.30; positive = its names lagged the market); long share 62%. Raw: long 8.40%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.28% | 0.38 | 0.29 |
| mid | 21% | 0.18% | 0.24 | 0.32 |
| high | 47% | 0.41% | 0.47 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.066% | -7.6% | 1858 |
| HPQ@2004-01-02 | HPQ | 0.048% | 5.6% | 2334 |
| NVAX@2004-01-02 | NVAX | 0.047% | 5.4% | 878 |
| CSC@2004-01-02 |  | -0.042% | -4.9% | 994 |
| ANR@2005-02-15 | ANR | 0.042% | 4.8% | 503 |
| STRP@2013-08-01 |  | -0.041% | -4.7% | 505 |
| TSRO@2012-06-28 |  | -0.039% | -4.5% | 1026 |
| PRTA@2012-12-21 | PRTA | -0.037% | -4.3% | 1519 |
| ICPT@2012-10-11 | ICPT | -0.033% | -3.8% | 1643 |
| CONN@2004-01-02 | CONN | 0.032% | 3.7% | 1466 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00300 | 103.9% | -0.3119% | -3.6% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.01196 | 18.5% | -0.2217% | -2.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00106 | 193.5% | -0.2050% | -2.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00133 | 134.8% | -0.1790% | -2.1% |  |
| 2012-02-14 | BKS@2004-01-02 | BKS | 0.01822 | 9.3% | 0.1690% | 2.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00102 | 151.2% | -0.1537% | -1.8% |  |
| 2018-02-09 | WAIR@2011-07-28 | WAIR | -0.00499 | 27.5% | -0.1372% | -1.6% |  |
| 2014-02-20 | CONN@2004-01-02 | CONN | -0.00314 | -42.8% | 0.1345% | 1.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00117 | 114.4% | -0.1337% | -1.5% |  |
| 2012-07-26 | WDC@2004-01-02 | WDC | 0.00583 | 20.9% | 0.1221% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.34 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **78,157**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
