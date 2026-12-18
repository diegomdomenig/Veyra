# r2_pa15_ou_expected_drift__clslow

The distance weighted 0.5 to 1.5 toward slower clusters (rank of the cluster median b): the sign the cluster terciles showed.

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.35** |
| Sharpe, gross, unsmoothed | 1.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.05 / 1.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.44 / 1.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.60 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 3.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.79 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 0.41% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.35 | 1.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.35 | 1.06 |
| residual Sharpe after momentum and reversal | 1.05 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 1.44 | 1.14 |
| rank IC x 100 | 0.25 | 0.24 |
| IC t-stat | 3.60 | 3.31 |
| P&L t-stat, gross, unsmoothed | 3.21 | 2.73 |
| Sharpe, gross, best-net half-life | 0.92 | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.35 | **1.05** | 0.05 | 0.25 | 0.40 |
| unsmoothed (h0) | 1.35 | 1.05 | 0.05 | 0.25 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.15 | 0.09 | -0.05 | 0.01 | 0.22 | 0.04 | -0.18 | 0.14 | -0.18 | -0.03 | -0.03 | -0.03 | -0.08 | 0.03 | 0.11 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.79 | 1.35 | -2.73% | 4.55% | 36.1% |
| 2 | -0.45 | 1.17 | -0.61% | 1.98% | 15.7% |
| 5 | -0.07 | 1.12 | -0.10% | 1.36% | 10.8% |
| 10 | 0.21 | 1.18 | 0.28% | 1.06% | 8.4% |
| 20 | 0.22 | 1.03 | 0.29% | 0.84% | 6.7% |
| 40 | 0.28 | 0.96 | 0.38% | 0.68% | 5.4% |
| 60 | 0.30 | 0.92 | 0.42% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.22 | 0.25 | 0.26 | 0.21 | 0.22 | 0.19 | 0.16 | 0.16 | 0.14 | 0.14 | 0.10 | 0.07 | 0.07 | 0.07 | 0.09 | 0.10 | 0.08 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 2.93 | -2.17 | 2.93 | -2.17 | 1.76 | 0.95 |
| 2013 | 0.09 | 1.10 | -4.57 | 1.10 | -4.57 | 0.67 | -0.28 |
| 2014 | 0.29 | 1.56 | -2.97 | 1.56 | -2.97 | 1.71 | 0.93 |
| 2015 | 0.38 | 1.53 | -2.89 | 1.53 | -2.89 | 0.69 | 0.02 |
| 2016 | 0.28 | 0.25 | -3.97 | 0.25 | -3.97 | 0.83 | 0.12 |
| 2017 | 0.06 | -0.30 | -4.82 | -0.30 | -4.82 | 0.26 | -0.51 |
| 2018 | 0.14 | 1.51 | -3.12 | 1.51 | -3.12 | 0.61 | -0.13 |
| 2019 | 0.03 | 0.29 | -3.28 | 0.29 | -3.28 | 0.30 | -0.36 |
| 2020 | 0.26 | 2.22 | 0.70 | 2.22 | 0.70 | 0.79 | 0.42 |
| 2021 | 0.58 | 2.49 | -0.25 | 2.49 | -0.25 | 2.07 | 1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.35

- Top 1% of name-days: 35% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.44 (return a year 2.18% against 2.07%).
- Against the market: long side 0.92% a year (Sharpe 1.16), short side 1.15% (Sharpe 1.28; positive = its names lagged the market); long share 45%. Raw: long 8.80%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.51% | 0.68 | 0.33 |
| mid | 42% | 0.86% | 1.00 | 0.33 |
| high | 34% | 0.70% | 0.96 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAKE@2004-01-02 | CAKE | 0.029% | 1.4% | 2479 |
| CLB@2004-01-02 | CLB | -0.029% | -1.4% | 2406 |
| FARO@2004-01-02 | FARO | 0.027% | 1.3% | 2446 |
| NVAX@2004-01-02 | NVAX | 0.026% | 1.3% | 704 |
| INSM@2004-01-02 | INSM | 0.026% | 1.3% | 1928 |
| MOH@2004-01-02 | MOH | 0.026% | 1.3% | 2401 |
| MSTR@2004-01-02 | MSTR | 0.026% | 1.2% | 2398 |
| ITCI@2014-01-31 | ITCI | -0.024% | -1.2% | 1411 |
| OKE@2004-01-02 | OKE | -0.024% | -1.2% | 2317 |
| AVII@2004-01-02 | SRPT | -0.024% | -1.2% | 2141 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00081 | 170.8% | 0.1382% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00099 | 130.4% | -0.1297% | -0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00107 | 109.7% | -0.1172% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00116 | 99.8% | 0.1158% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00079 | 145.0% | 0.1141% | 0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00100 | 112.4% | 0.1121% | 0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00128 | 81.1% | -0.1040% | -0.5% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00157 | 66.2% | -0.1037% | -0.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00116 | -87.3% | -0.1014% | -0.5% | yes |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00115 | -85.4% | 0.0984% | 0.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.35 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **29,458**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
