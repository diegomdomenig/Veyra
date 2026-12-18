# r2_ps45_rule201_trigger_daily__1530_exp_up

__1530_exp, only names above the close of t-1 at 15:30 of t (rebounding).

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.43** |
| Sharpe, gross, unsmoothed | 1.43 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.47 / 1.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.41 / 1.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 93% / 55% / -6% |
| rank IC (1 session ahead), mean | -0.0069 |
| IC information ratio, annualised | -0.82 |
| IC t-stat (Newey-West, 10 lags) | -2.06 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0051 / 0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.75 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -2.22 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 15.0% |
| cost-model cost a year | 12.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.20% / 2.29% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 53% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.38.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.43 | 1.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.43 | 1.27 |
| residual Sharpe after momentum and reversal | 1.47 | 1.36 |
| Sharpe, gross, returns clipped at ±30% | 1.41 | 1.27 |
| rank IC x 100 | -0.69 | -0.18 |
| IC t-stat | -2.06 | -0.76 |
| P&L t-stat, gross, unsmoothed | 4.75 | 4.23 |
| Sharpe, gross, best-net half-life | 0.45 | 1.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.19 |
| best-net half-life | 5 | 0 |
| style R² | 0.11 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.43 | **1.47** | 0.01 | -0.12 | 0.00 |
| unsmoothed (h0) | 1.43 | 1.47 | 0.01 | -0.12 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | -0.23 | 0.05 | 0.06 | -0.17 | -0.02 | 0.01 | 0.06 | -0.03 | -0.09 | -0.03 | 0.10 | -0.00 | -0.00 | 0.11 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 1.43 | -0.95% | 11.43% | 90.7% |
| 2 | -0.17 | 0.53 | -0.96% | 3.79% | 30.1% |
| 5 | -0.01 | 0.45 | -0.05% | 1.89% | 15.0% |
| 10 | -0.35 | 0.00 | -1.48% | 1.24% | 9.8% |
| 20 | -0.36 | -0.08 | -1.47% | 0.91% | 7.2% |
| 40 | -0.27 | -0.02 | -1.12% | 0.79% | 6.2% |
| 60 | -0.21 | 0.02 | -0.92% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.69 | -0.40 | -0.24 | -0.79 | -0.64 | -0.82 | -0.69 | -0.72 | -0.38 | -0.41 | -0.32 | -0.50 | -0.18 | -0.66 | -0.75 | -0.51 | -0.17 | 0.17 | -0.41 | -0.71 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.31 | 1.11 | -0.45 | 1.11 | -0.45 | -0.21 | -0.53 |
| 2013 | -0.91 | 1.71 | 0.64 | 1.71 | 0.64 | 3.03 | 2.71 |
| 2014 | -0.80 | 2.68 | 0.86 | 2.68 | 0.86 | 2.02 | 1.46 |
| 2015 | -0.83 | 2.49 | 1.07 | 2.49 | 1.07 | 1.05 | 0.55 |
| 2016 | 0.57 | -1.00 | -2.83 | -1.00 | -2.83 | -1.02 | -1.60 |
| 2017 | -0.87 | 0.68 | -0.94 | 0.68 | -0.94 | -0.21 | -0.80 |
| 2018 | 0.15 | 3.10 | 1.06 | 3.10 | 1.06 | 0.38 | -0.31 |
| 2019 | 0.04 | 0.65 | -1.17 | 0.65 | -1.17 | -0.53 | -1.18 |
| 2020 | -0.24 | 1.93 | 0.60 | 1.93 | 0.60 | 0.60 | 0.08 |
| 2021 | -3.09 | 1.00 | -0.51 | 1.00 | -0.51 | -0.60 | -0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.43

- Top 1% of name-days: 93% of the gross P&L (55% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.41 (return a year 10.21% against 10.62%).
- Against the market: long side 0.10% a year (Sharpe 0.03), short side 10.53% (Sharpe 1.27; positive = its names lagged the market); long share 1%. Raw: long 3.28%, short 7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 3.41% | 0.69 | 0.19 |
| mid | 48% | 5.10% | 1.16 | 0.19 |
| high | 20% | 2.11% | 0.54 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVEO@2010-03-12 | AVEO | 0.414% | 3.9% | 151 |
| CRC@2014-12-01 | CRC | -0.387% | -3.6% | 561 |
| GTT@2013-06-17 | GTT | -0.349% | -3.3% | 524 |
| YELL@2004-01-02 | YRCW | -0.298% | -2.8% | 756 |
| ZFGN@2014-06-19 | ZFGN | 0.295% | 2.8% | 175 |
| TGI@2004-01-02 | TGI | -0.290% | -2.7% | 1366 |
| SPWRA@2008-09-30 | SPWR | -0.287% | -2.7% | 1303 |
| BE@2018-07-25 | BE | -0.275% | -2.6% | 349 |
| OSTK@2004-01-02 | OSTK | 0.274% | 2.6% | 1201 |
| ZYNE@2015-08-05 | ZYNE | 0.257% | 2.4% | 371 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-05-02 | AVEO@2010-03-12 | AVEO | -0.08178 | -49.6% | 4.0579% | 3.8% |  |
| 2016-05-25 | AVII@2004-01-02 | SRPT | -0.11301 | 26.6% | -3.0092% | -2.8% |  |
| 2013-11-05 | YELL@2004-01-02 | YRCW | -0.09816 | 28.0% | -2.7467% | -2.6% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | -0.05315 | -50.7% | 2.6956% | 2.5% |  |
| 2014-10-16 | NLNK@2011-11-11 | NLNK | -0.09995 | 25.3% | -2.5262% | -2.4% |  |
| 2021-01-05 | MARA@2014-07-28 | MARA | -0.10125 | 23.4% | -2.3727% | -2.2% |  |
| 2020-05-27 | TGI@2004-01-02 | TGI | -0.07549 | 30.7% | -2.3154% | -2.2% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.03500 | 61.9% | -2.1654% | -2.0% |  |
| 2013-06-28 | ANV@2007-05-10 | ANV | -0.12029 | 16.8% | -2.0158% | -1.9% |  |
| 2013-05-31 | UNXLD@2010-12-10 | UNXL | -0.08574 | -23.1% | 1.9809% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.52 | -0.40 | -0.72 |

## Trials

Trials in this window, every evaluation counted: **47,896**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
