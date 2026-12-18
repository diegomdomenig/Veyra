# r2_pa15_ou_expected_drift__k35

__kmed with the crossing at 0.35 (follow more of the window).

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.31** |
| Sharpe, gross, unsmoothed | 1.30 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.20 / 1.15 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.35 / 1.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.15 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.11 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 1.24% |
| daily turnover | 9.8% |
| cost-model cost a year | 2.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / 1.34% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.31 | 0.92 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.30 | 0.92 |
| residual Sharpe after momentum and reversal | 1.20 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 1.35 | 0.96 |
| rank IC x 100 | 0.14 | 0.10 |
| IC t-stat | 1.15 | 0.80 |
| P&L t-stat, gross, unsmoothed | 3.11 | 2.64 |
| Sharpe, gross, best-net half-life | 1.20 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.34 |
| best-net half-life | 5 | 5 |
| style R² | 0.44 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.31 | **1.20** | -0.11 | 0.39 | 0.43 |
| unsmoothed (h0) | 1.30 | 1.15 | -0.07 | 0.45 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.35 | -0.01 | -0.11 | 0.07 | 0.27 | -0.26 | -0.46 | -0.01 | -0.29 | 0.13 | 0.25 | 0.16 | 0.17 | -0.04 | 0.44 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 1.30 | -1.17% | 4.04% | 32.1% |
| 2 | 0.45 | 1.31 | 1.04% | 1.76% | 14.0% |
| 5 | 0.55 | 1.20 | 1.24% | 1.23% | 9.8% |
| 10 | 0.46 | 1.00 | 1.05% | 0.99% | 7.8% |
| 20 | 0.30 | 0.75 | 0.74% | 0.83% | 6.6% |
| 40 | 0.11 | 0.46 | 0.31% | 0.71% | 5.7% |
| 60 | 0.02 | 0.32 | 0.05% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.14 | 0.16 | 0.12 | 0.08 | 0.08 | 0.05 | 0.05 | 0.01 | 0.01 | 0.01 | -0.05 | -0.02 | -0.03 | -0.04 | -0.03 | -0.05 | -0.10 | -0.09 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 2.45 | 1.09 | 2.59 | -0.43 | 2.52 | 1.58 |
| 2013 | 0.18 | 0.77 | -0.93 | 1.21 | -2.49 | 0.49 | -0.72 |
| 2014 | 0.18 | 0.66 | -0.72 | 0.23 | -2.73 | 0.25 | -0.75 |
| 2015 | -0.26 | -0.42 | -1.72 | -0.19 | -2.99 | -1.01 | -1.91 |
| 2016 | 0.44 | 2.55 | 1.37 | 1.98 | -0.60 | 2.59 | 1.73 |
| 2017 | 0.17 | 0.85 | -0.66 | 0.73 | -2.66 | 0.88 | -0.17 |
| 2018 | -0.10 | 0.61 | -0.73 | 1.49 | -1.48 | 0.16 | -0.79 |
| 2019 | -0.29 | 0.73 | -0.49 | -0.04 | -2.69 | 1.13 | 0.25 |
| 2020 | 0.42 | 2.19 | 1.80 | 2.36 | 1.56 | 2.09 | 1.78 |
| 2021 | 0.27 | 2.48 | 1.65 | 2.38 | 0.72 | 2.28 | 1.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.31

- Top 1% of name-days: 70% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 3.09% against 3.05%).
- Against the market: long side 1.53% a year (Sharpe 1.28), short side 1.53% (Sharpe 1.24; positive = its names lagged the market); long share 50%. Raw: long 9.40%, short -6.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.80% | 0.86 | 0.33 |
| mid | 44% | 1.33% | 1.30 | 0.33 |
| high | 30% | 0.93% | 0.84 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.046% | 1.5% | 1973 |
| TGI@2004-01-02 | TGI | 0.039% | 1.3% | 2496 |
| GLNG@2004-01-02 | GLNG | 0.033% | 1.1% | 2466 |
| GKOS@2015-06-25 | GKOS | 0.026% | 0.9% | 1283 |
| LL@2007-11-09 | LL | 0.026% | 0.9% | 2049 |
| ASF@2004-01-02 | NSP | -0.026% | -0.9% | 2362 |
| BOOT@2014-10-30 | BOOT | -0.026% | -0.8% | 1372 |
| GBX@2004-01-02 | GBX | 0.025% | 0.8% | 2503 |
| MRTX@2013-07-15 | MRTX | -0.023% | -0.8% | 967 |
| WLL@2004-01-02 | WLL | -0.022% | -0.7% | 1845 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00121 | 170.8% | 0.2065% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00098 | 193.5% | -0.1904% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00105 | 130.4% | 0.1369% | 0.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00103 | 112.2% | -0.1159% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00097 | 119.6% | 0.1159% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00106 | 109.7% | 0.1158% | 0.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00150 | 74.6% | 0.1122% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00097 | 112.4% | -0.1085% | -0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00075 | 130.0% | 0.0981% | 0.3% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00127 | 74.1% | -0.0943% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.30

- Top 1% of name-days: 63% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 3.20% against 3.12%).
- Against the market: long side 1.53% a year (Sharpe 1.27), short side 1.60% (Sharpe 1.23; positive = its names lagged the market); long share 49%. Raw: long 9.41%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.91% | 0.95 | 0.33 |
| mid | 39% | 1.21% | 1.14 | 0.33 |
| high | 32% | 1.01% | 0.93 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.039% | 1.2% | 2414 |
| TGI@2004-01-02 | TGI | 0.036% | 1.1% | 2450 |
| INSM@2004-01-02 | INSM | 0.036% | 1.1% | 1928 |
| LL@2007-11-09 | LL | 0.033% | 1.0% | 1995 |
| KMRT@2004-01-02 | SHLD | -0.028% | -0.9% | 1376 |
| GKOS@2015-06-25 | GKOS | 0.028% | 0.9% | 1259 |
| PCR@2004-01-02 | TPC | 0.028% | 0.9% | 2420 |
| TDSC@2004-01-02 | DDD | -0.026% | -0.8% | 2260 |
| BOOT@2014-10-30 | BOOT | -0.025% | -0.8% | 1305 |
| WLL@2004-01-02 | WLL | -0.025% | -0.8% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00129 | 170.8% | 0.2196% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00074 | 193.5% | -0.1436% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00107 | 130.4% | 0.1401% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00124 | 95.1% | -0.1178% | -0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00107 | 109.7% | 0.1173% | 0.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00104 | 112.2% | -0.1169% | -0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00101 | 112.4% | -0.1137% | -0.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00146 | 74.6% | 0.1086% | 0.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00116 | -87.3% | -0.1016% | -0.3% | yes |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00177 | 55.7% | -0.0984% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.13 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **29,892**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
