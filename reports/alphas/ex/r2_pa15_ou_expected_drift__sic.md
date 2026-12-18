# r2_pa15_ou_expected_drift__sic

PA15 with b shrunk halfway to its 2-digit SIC median.

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.40** |
| Sharpe, gross, unsmoothed | 1.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.12 / 1.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.49 / 1.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 3.33 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 3.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.71 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.38% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.40 | 1.09 |
| best-gross half-life | 0 | 40 |
| Sharpe, gross, unsmoothed | 1.40 | 1.05 |
| residual Sharpe after momentum and reversal | 1.12 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 1.49 | 1.10 |
| rank IC x 100 | 0.24 | 0.22 |
| IC t-stat | 3.33 | 2.92 |
| P&L t-stat, gross, unsmoothed | 3.22 | 2.66 |
| Sharpe, gross, best-net half-life | 1.13 | 1.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.51 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.40 | **1.12** | 0.05 | 0.26 | 0.41 |
| unsmoothed (h0) | 1.40 | 1.12 | 0.05 | 0.26 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.18 | 0.04 | -0.03 | 0.01 | 0.23 | -0.07 | -0.17 | 0.09 | -0.22 | 0.01 | 0.02 | 0.01 | -0.05 | 0.00 | 0.13 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.71 | 1.40 | -2.65% | 4.59% | 36.4% |
| 2 | -0.38 | 1.27 | -0.52% | 2.01% | 16.0% |
| 5 | -0.01 | 1.21 | -0.02% | 1.38% | 10.9% |
| 10 | 0.31 | 1.28 | 0.42% | 1.07% | 8.5% |
| 20 | 0.40 | 1.22 | 0.54% | 0.85% | 6.8% |
| 40 | 0.48 | 1.17 | 0.65% | 0.69% | 5.5% |
| 60 | 0.50 | 1.13 | 0.69% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.24 | 0.25 | 0.25 | 0.24 | 0.24 | 0.21 | 0.18 | 0.18 | 0.17 | 0.16 | 0.13 | 0.11 | 0.09 | 0.08 | 0.10 | 0.11 | 0.08 | 0.08 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 3.94 | -0.96 | 3.94 | -0.96 | 2.26 | 1.50 |
| 2013 | 0.10 | 1.23 | -4.19 | 1.23 | -4.19 | 1.49 | 0.53 |
| 2014 | 0.28 | 1.33 | -3.18 | 1.33 | -3.18 | 1.21 | 0.45 |
| 2015 | 0.36 | 1.17 | -3.30 | 1.17 | -3.30 | 0.74 | -0.01 |
| 2016 | 0.26 | 0.10 | -4.06 | 0.10 | -4.06 | 1.77 | 1.03 |
| 2017 | 0.02 | -0.68 | -5.33 | -0.68 | -5.33 | -0.14 | -0.92 |
| 2018 | 0.12 | 1.61 | -2.90 | 1.61 | -2.90 | 0.42 | -0.31 |
| 2019 | 0.03 | 0.12 | -3.50 | 0.12 | -3.50 | 0.51 | -0.16 |
| 2020 | 0.25 | 2.51 | 1.00 | 2.51 | 1.00 | 1.21 | 0.85 |
| 2021 | 0.53 | 2.41 | -0.28 | 2.41 | -0.28 | 2.25 | 1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.40

- Top 1% of name-days: 44% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.49 (return a year 2.29% against 2.19%).
- Against the market: long side 1.18% a year (Sharpe 1.34), short side 1.02% (Sharpe 1.08; positive = its names lagged the market); long share 54%. Raw: long 9.05%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.51% | 0.65 | 0.33 |
| mid | 44% | 0.97% | 1.12 | 0.33 |
| high | 32% | 0.71% | 0.96 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAKE@2004-01-02 | CAKE | 0.036% | 1.6% | 2479 |
| MOH@2004-01-02 | MOH | 0.032% | 1.4% | 2401 |
| MSTR@2004-01-02 | MSTR | 0.031% | 1.4% | 2417 |
| AVII@2004-01-02 | SRPT | -0.029% | -1.3% | 2162 |
| NVAX@2004-01-02 | NVAX | 0.027% | 1.2% | 704 |
| CLB@2004-01-02 | CLB | -0.026% | -1.2% | 2406 |
| LE@2014-04-07 | LE | 0.026% | 1.2% | 1538 |
| CAND@2004-01-02 | ICON | -0.026% | -1.2% | 1387 |
| FARO@2004-01-02 | FARO | 0.026% | 1.2% | 2446 |
| GBX@2004-01-02 | GBX | 0.024% | 1.1% | 2457 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00118 | 145.0% | 0.1710% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00110 | 130.4% | -0.1431% | -0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00119 | 112.4% | 0.1339% | 0.6% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00198 | 66.2% | -0.1310% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00127 | 99.8% | 0.1270% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00101 | 121.7% | 0.1229% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00107 | 108.0% | -0.1160% | -0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00136 | 81.1% | -0.1106% | -0.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00126 | 85.3% | -0.1079% | -0.5% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | -0.00234 | -44.4% | 0.1038% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.36 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **28,016**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
