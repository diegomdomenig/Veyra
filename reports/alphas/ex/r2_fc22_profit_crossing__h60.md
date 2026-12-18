# r2_fc22_profit_crossing__h60

Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four consecutive losses (each as first reported and public by then), down-event at net_income_q < 0 after at least four profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 60 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 39% / 15% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.26 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0033 / -1.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.54 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 8.3% |
| cost-model cost a year | 4.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.22% / 1.64% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.56 |
| residual Sharpe after momentum and reversal | 0.37 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.56 |
| rank IC x 100 | 0.05 | 0.18 |
| IC t-stat | 0.26 | 1.33 |
| P&L t-stat, gross, unsmoothed | 1.54 | 1.88 |
| Sharpe, gross, best-net half-life | 0.48 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.21 |
| best-net half-life | 0 | 0 |
| style R² | 0.21 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.37** | 0.27 | -0.01 | 0.18 |
| unsmoothed (h0) | 0.48 | 0.37 | 0.27 | -0.01 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.10 | 0.16 | -0.03 | -0.00 | 0.02 | 0.39 | 0.00 | 0.14 | 0.03 | -0.22 | -0.24 | -0.26 | -0.18 | 0.20 | 0.21 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.48 | 0.13% | 1.04% | 8.3% |
| 2 | -0.14 | 0.19 | -0.40% | 0.72% | 5.7% |
| 5 | -0.21 | 0.08 | -0.63% | 0.61% | 4.8% |
| 10 | -0.22 | 0.05 | -0.64% | 0.54% | 4.3% |
| 20 | -0.26 | -0.00 | -0.72% | 0.47% | 3.7% |
| 40 | -0.34 | -0.08 | -0.86% | 0.40% | 3.1% |
| 60 | -0.37 | -0.12 | -0.90% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.04 | 0.07 | 0.07 | 0.08 | 0.10 | 0.09 | 0.13 | 0.09 | 0.07 | 0.14 | 0.10 | 0.13 | 0.14 | 0.14 | 0.07 | 0.05 | -0.01 | 0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.47 | 1.82 | 1.33 | 1.82 | 1.33 | 1.82 | 1.33 |
| 2013 | -0.00 | 0.14 | -0.43 | 0.14 | -0.43 | 0.14 | -0.43 |
| 2014 | 0.35 | 0.23 | -0.30 | 0.23 | -0.30 | 0.23 | -0.30 |
| 2015 | -0.39 | 0.92 | 0.49 | 0.92 | 0.49 | 0.92 | 0.49 |
| 2016 | 0.39 | 0.47 | 0.05 | 0.47 | 0.05 | 0.47 | 0.05 |
| 2017 | -0.00 | 0.63 | 0.14 | 0.63 | 0.14 | 0.63 | 0.14 |
| 2018 | 0.69 | 0.61 | 0.13 | 0.61 | 0.13 | 0.61 | 0.13 |
| 2019 | -0.87 | -0.49 | -0.93 | -0.49 | -0.93 | -0.49 | -0.93 |
| 2020 | -0.60 | -0.11 | -0.41 | -0.11 | -0.41 | -0.11 | -0.41 |
| 2021 | 1.43 | 1.11 | 0.67 | 1.11 | 0.67 | 1.11 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: 1% of the gross P&L (39% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.41% against 1.42%).
- Against the market: long side -0.22% a year (Sharpe -0.09), short side 1.64% (Sharpe 0.55; positive = its names lagged the market); long share -15%. Raw: long 7.15%, short -5.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.70% | 0.40 | 0.34 |
| mid | 34% | 0.49% | 0.28 | 0.33 |
| high | 17% | 0.24% | 0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MSTR@2004-01-02 | MSTR | -0.177% | -12.4% | 2499 |
| X@2004-01-02 | X | 0.136% | 9.6% | 2499 |
| NKTR@2004-01-02 | NKTR | 0.120% | 8.4% | 2499 |
| EDIT@2016-02-03 | EDIT | 0.115% | 8.1% | 1203 |
| OCN@2004-01-02 | OCN | 0.103% | 7.2% | 1123 |
| RGNX@2015-09-17 | RGNX | 0.102% | 7.2% | 1032 |
| GPRO@2014-06-26 | GPRO | -0.096% | -6.7% | 1229 |
| LGF@2004-01-02 | LGF.A | 0.095% | 6.7% | 2478 |
| IPOA@2017-09-29 | SPCE | -0.094% | -6.6% | 534 |
| LC@2014-12-11 | LC | -0.093% | -6.5% | 816 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00688 | 114.4% | -0.7873% | -5.5% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.01648 | -44.4% | 0.7310% | 5.1% |  |
| 2021-02-01 | GEB@2004-01-02 | INO | 0.01589 | 33.0% | 0.5245% | 3.7% |  |
| 2019-08-05 | CARSw@2017-05-18 | CARS | -0.01452 | -34.5% | 0.5007% | 3.5% |  |
| 2015-10-29 | ECHO@2009-10-02 | ECHO | -0.01408 | 34.3% | -0.4832% | -3.4% |  |
| 2020-11-05 | ACTY@2004-02-05 | PEIX | 0.01729 | 26.4% | 0.4567% | 3.2% |  |
| 2021-07-20 | SWI@2018-10-19 | SWI | -0.01131 | -39.7% | 0.4492% | 3.2% |  |
| 2016-01-11 | AFFX@2004-01-02 | AFFX | -0.00871 | 51.6% | -0.4492% | -3.2% |  |
| 2014-06-13 | OPEN@2009-05-21 | OPEN | -0.00906 | 48.3% | -0.4380% | -3.1% |  |
| 2018-12-21 | PRGO@2004-01-02 | PRGO | -0.01436 | -29.3% | 0.4204% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.04 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **67,741**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
