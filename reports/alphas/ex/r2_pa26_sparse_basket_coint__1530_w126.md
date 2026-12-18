# r2_pa26_sparse_basket_coint__1530_w126

__w126 with the spread at 15:30 of t.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.36** |
| Sharpe, gross, unsmoothed | 1.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.20 / 1.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.36 / 1.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 14% / 29% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.12 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.40 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.44 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -1.15 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 7.8% |
| cost-model cost a year | 2.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 0.30% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.36 | 1.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.36 | 1.22 |
| residual Sharpe after momentum and reversal | 1.20 | 1.10 |
| Sharpe, gross, returns clipped at ±30% | 1.36 | 1.22 |
| rank IC x 100 | 0.12 | 0.06 |
| IC t-stat | 1.12 | 0.50 |
| P&L t-stat, gross, unsmoothed | 3.40 | 2.99 |
| Sharpe, gross, best-net half-life | 0.49 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.17 |
| best-net half-life | 20 | 10 |
| style R² | 0.45 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.36 | **1.20** | -0.07 | 0.26 | 0.25 |
| unsmoothed (h0) | 1.36 | 1.20 | -0.07 | 0.26 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.23 | -0.07 | -0.11 | 0.10 | 0.14 | -0.53 | -0.23 | -0.15 | -0.31 | 0.23 | 0.25 | 0.21 | 0.18 | -0.12 | 0.45 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.44 | 1.36 | -2.92% | 5.42% | 43.0% |
| 2 | -0.38 | 1.22 | -0.74% | 2.84% | 22.5% |
| 5 | -0.33 | 0.94 | -0.60% | 2.04% | 16.2% |
| 10 | -0.24 | 0.75 | -0.42% | 1.45% | 11.5% |
| 20 | -0.22 | 0.49 | -0.38% | 0.98% | 7.8% |
| 40 | -0.32 | 0.18 | -0.58% | 0.66% | 5.2% |
| 60 | -0.56 | -0.15 | -1.07% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | -0.01 | -0.02 | -0.07 | -0.04 | -0.02 | -0.01 | -0.03 | -0.07 | -0.11 | -0.11 | -0.08 | -0.10 | -0.12 | -0.14 | -0.21 | -0.18 | -0.18 | -0.15 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 2.36 | -1.12 | 2.36 | -1.12 | 2.42 | 1.67 |
| 2013 | 0.31 | 1.26 | -3.41 | 1.26 | -3.41 | 0.26 | -0.76 |
| 2014 | 0.01 | 1.01 | -3.14 | 1.01 | -3.14 | 0.13 | -0.82 |
| 2015 | 0.30 | 2.49 | -1.24 | 2.49 | -1.24 | -1.22 | -2.08 |
| 2016 | 0.55 | 3.60 | 0.27 | 3.60 | 0.27 | 2.67 | 1.84 |
| 2017 | 0.20 | 0.40 | -4.18 | 0.40 | -4.18 | -0.29 | -1.30 |
| 2018 | -0.31 | 0.92 | -3.04 | 0.92 | -3.04 | 0.32 | -0.51 |
| 2019 | -0.07 | -0.63 | -3.80 | -0.63 | -3.80 | -0.08 | -0.82 |
| 2020 | -0.01 | 1.93 | 0.55 | 1.93 | 0.55 | 0.26 | -0.16 |
| 2021 | -0.10 | 0.88 | -1.81 | 0.88 | -1.81 | 0.58 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.36

- Top 1% of name-days: 61% of the gross P&L (14% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 1.36 (return a year 2.69% against 2.75%).
- Against the market: long side 1.57% a year (Sharpe 1.15), short side 1.18% (Sharpe 0.89; positive = its names lagged the market); long share 57%. Raw: long 9.45%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.75% | 0.62 | 0.31 |
| mid | 42% | 1.15% | 0.93 | 0.34 |
| high | 31% | 0.85% | 0.80 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SEDG@2015-03-26 | SEDG | 0.102% | 3.7% | 942 |
| APPF@2015-06-26 | APPF | 0.100% | 3.6% | 573 |
| LII@2004-01-02 | LII | 0.085% | 3.1% | 1287 |
| ISRG@2004-01-02 | ISRG | 0.083% | 3.0% | 1056 |
| VECO@2004-01-02 | VECO | 0.078% | 2.8% | 1116 |
| BE@2018-07-25 | BE | 0.078% | 2.8% | 369 |
| AGIO@2013-07-24 | AGIO | 0.074% | 2.7% | 1000 |
| ATNX@2017-06-14 | ATNX | 0.071% | 2.6% | 205 |
| KNw@2014-02-14 | KN | 0.070% | 2.5% | 797 |
| PCLN@2004-01-02 | BKNG | 0.057% | 2.1% | 1210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | KMT@2004-01-02 | KMT | -0.04359 | 17.2% | -0.7491% | -2.7% |  |
| 2020-04-06 | VECO@2004-01-02 | VECO | 0.04432 | 15.5% | 0.6888% | 2.5% |  |
| 2020-03-19 | BE@2018-07-25 | BE | 0.01575 | 42.3% | 0.6669% | 2.4% |  |
| 2020-03-24 | ISRG@2004-01-02 | ISRG | 0.03592 | 17.4% | 0.6267% | 2.3% |  |
| 2020-04-06 | HLNE@2017-03-01 | HLNE | 0.05698 | 10.8% | 0.6161% | 2.2% |  |
| 2020-03-24 | BE@2018-07-25 | BE | 0.01322 | 44.5% | 0.5879% | 2.1% |  |
| 2020-04-01 | Z@2011-07-20 | Z | 0.04345 | -12.7% | -0.5525% | -2.0% |  |
| 2020-04-06 | WDC@2004-01-02 | WDC | -0.04113 | 13.3% | -0.5490% | -2.0% |  |
| 2020-04-06 | SEDG@2015-03-26 | SEDG | 0.03391 | 14.3% | 0.4858% | 1.8% |  |
| 2020-04-01 | VECO@2004-01-02 | VECO | 0.03229 | -14.9% | -0.4825% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.11 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **60,776**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
