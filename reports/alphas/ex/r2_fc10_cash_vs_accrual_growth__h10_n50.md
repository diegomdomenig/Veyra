# r2_fc10_cash_vs_accrual_growth__h10_n50

The main score held 10 sessions from the 10-Q, on sessions where at least 50 names have one (no position otherwise).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.68** |
| Sharpe, gross, unsmoothed | 1.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.61 / 1.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.72 / 1.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 23% / 6% |
| rank IC (1 session ahead), mean | 0.0145 |
| IC information ratio, annualised | 2.84 |
| IC t-stat (Newey-West, 10 lags) | 7.48 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0144 / 7.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.13 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 0.12% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 13% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.15.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.68 | 1.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.68 | 1.56 |
| residual Sharpe after momentum and reversal | 1.61 | 1.55 |
| Sharpe, gross, returns clipped at ±30% | 1.72 | 1.60 |
| rank IC x 100 | 1.45 | 1.43 |
| IC t-stat | 7.48 | 7.13 |
| P&L t-stat, gross, unsmoothed | 5.13 | 4.76 |
| Sharpe, gross, best-net half-life | 0.62 | 1.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.06 |
| best-net half-life | 40 | 0 |
| style R² | 0.08 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.68 | **1.61** | 0.03 | 0.05 | 0.01 |
| unsmoothed (h0) | 1.68 | 1.61 | 0.03 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | -0.00 | -0.02 | -0.00 | -0.12 | 0.21 | -0.03 | 0.06 | 0.03 | -0.04 | -0.05 | -0.02 | -0.07 | 0.10 | 0.08 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 1.68 | 0.16% | 4.21% | 33.4% |
| 2 | -0.13 | 1.35 | -0.33% | 3.56% | 28.3% |
| 5 | -0.67 | 0.83 | -1.47% | 3.09% | 24.5% |
| 10 | -0.56 | 0.93 | -1.15% | 2.84% | 22.6% |
| 20 | -0.73 | 0.45 | -1.16% | 1.63% | 12.9% |
| 40 | 0.18 | 0.62 | 0.28% | 0.43% | 3.4% |
| 60 | 0.10 | 0.50 | 0.16% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.45 | 0.98 | 0.60 | 0.55 | 0.49 | 0.43 | 0.42 | 0.59 | 0.50 | 0.19 | 0.05 | 0.00 | 0.18 | 0.13 | 0.18 | 0.02 | -0.00 | 0.16 | 0.32 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.30 | 2.95 | 0.97 | 2.95 | 0.97 | 2.03 | 1.48 |
| 2013 | 1.23 | 1.95 | -0.74 | 1.95 | -0.74 | 0.77 | 0.16 |
| 2014 | 1.40 | 2.51 | 0.30 | 2.51 | 0.30 | 0.28 | -0.23 |
| 2015 | 1.65 | 2.59 | 0.67 | 2.59 | 0.67 | 1.41 | 0.87 |
| 2016 | 2.46 | 3.06 | 1.36 | 3.06 | 1.36 | 0.74 | 0.25 |
| 2017 | 2.16 | 2.14 | 0.11 | 2.14 | 0.11 | 1.02 | 0.60 |
| 2018 | 1.48 | 1.57 | -0.25 | 1.57 | -0.25 | 0.97 | 0.52 |
| 2019 | 1.01 | 0.38 | -1.15 | 0.38 | -1.15 | 0.60 | 0.13 |
| 2020 | 0.34 | 1.19 | 0.27 | 1.19 | 0.27 | -1.76 | -2.09 |
| 2021 | 0.73 | 0.86 | -0.78 | 0.86 | -0.78 | 1.66 | 1.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.68

- Top 1% of name-days: 47% of the gross P&L (23% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.72 (return a year 4.53% against 4.54%).
- Against the market: long side 2.94% a year (Sharpe 1.06), short side 1.58% (Sharpe 0.58; positive = its names lagged the market); long share 65%. Raw: long 8.39%, short -3.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 2.29% | 1.24 | 0.20 |
| mid | 9% | 0.41% | 0.24 | 0.21 |
| high | 40% | 1.84% | 1.09 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLCE@2004-01-02 | PLCE | -0.196% | -4.3% | 366 |
| GIII@2004-01-02 | GIII | 0.190% | 4.2% | 326 |
| FRAN@2011-07-22 | FRAN | -0.190% | -4.2% | 197 |
| JWN@2004-01-02 | JWN | 0.169% | 3.7% | 369 |
| DOMO@2018-06-29 | DOMO | 0.167% | 3.7% | 52 |
| LE@2014-04-07 | LE | -0.164% | -3.6% | 246 |
| FLXN@2014-02-12 |  | -0.164% | -3.6% | 200 |
| GMCR@2004-01-02 | GMCR | 0.155% | 3.4% | 140 |
| CTRN@2005-05-18 | CTRN | 0.148% | 3.3% | 239 |
| SPAQ@2018-10-02 | FSR | 0.147% | 3.2% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-01 | MYOV@2016-10-27 | MYOV | 0.03528 | 38.2% | 1.3479% | 3.0% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.01641 | 81.1% | -1.3304% | -2.9% |  |
| 2020-04-06 | LE@2014-04-07 | LE | 0.04367 | 27.9% | 1.2176% | 2.7% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.01580 | 71.9% | 1.1364% | 2.5% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.02760 | 38.4% | 1.0591% | 2.3% |  |
| 2016-09-21 | CONN@2004-01-02 | CONN | 0.05090 | 16.9% | 0.8618% | 1.9% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.01298 | 58.4% | -0.7579% | -1.7% |  |
| 2020-12-22 | GME@2004-01-02 | GME | -0.02820 | 25.3% | -0.7135% | -1.6% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.01294 | 52.7% | 0.6818% | 1.5% |  |
| 2020-03-19 | BNFT@2013-09-18 | BNFT | -0.01965 | 34.6% | -0.6804% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 2.24 | 0.77 | 1.04 |

## Trials

Trials in this window, every evaluation counted: **49,408**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
