# r2_pa25_cluster_rel_rev__ou_nohl

PA25 (a) without the half-life gate (does the gate add anything?).

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.68 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.96 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 12% / -8% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.46 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.93 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.52% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.74 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.74 | 0.48 |
| residual Sharpe after momentum and reversal | 0.68 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.73 |
| rank IC x 100 | 0.12 | 0.09 |
| IC t-stat | 1.46 | 1.04 |
| P&L t-stat, gross, unsmoothed | 1.93 | 1.42 |
| Sharpe, gross, best-net half-life | 0.85 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.16 |
| best-net half-life | 40 | 40 |
| style R² | 0.18 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.96 | **0.68** | 0.01 | 0.17 | 0.18 |
| unsmoothed (h0) | 0.74 | 0.24 | 0.04 | 0.29 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.20 | 0.06 | -0.10 | 0.07 | 0.20 | -0.07 | -0.30 | 0.03 | -0.27 | 0.07 | 0.08 | 0.03 | -0.00 | -0.01 | 0.18 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.58 | 0.74 | -4.08% | 5.01% | 39.8% |
| 2 | -0.89 | 0.74 | -1.38% | 2.28% | 18.1% |
| 5 | -0.38 | 0.82 | -0.57% | 1.56% | 12.4% |
| 10 | -0.02 | 0.96 | -0.03% | 1.20% | 9.5% |
| 20 | 0.12 | 0.93 | 0.18% | 0.94% | 7.5% |
| 40 | 0.17 | 0.85 | 0.25% | 0.75% | 6.0% |
| 60 | 0.15 | 0.78 | 0.23% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.12 | 0.10 | 0.09 | 0.14 | 0.16 | 0.12 | 0.11 | 0.10 | 0.12 | 0.10 | 0.07 | 0.10 | 0.07 | 0.08 | 0.11 | 0.09 | 0.09 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 2.49 | 1.14 | 2.68 | -2.25 | 2.55 | 1.64 |
| 2013 | -0.23 | -0.45 | -2.07 | -1.21 | -7.16 | -0.31 | -1.39 |
| 2014 | 0.02 | 1.54 | 0.37 | -0.06 | -4.69 | 1.16 | 0.30 |
| 2015 | 0.30 | 0.87 | -0.22 | 1.12 | -3.04 | 0.85 | 0.08 |
| 2016 | 0.10 | 1.20 | 0.04 | 0.11 | -4.25 | 1.70 | 0.83 |
| 2017 | 0.04 | 0.33 | -1.09 | -0.88 | -5.64 | 1.24 | 0.20 |
| 2018 | 0.07 | -0.58 | -1.92 | 0.91 | -3.77 | -0.53 | -1.43 |
| 2019 | 0.10 | 0.18 | -0.97 | -0.29 | -4.12 | 0.65 | -0.15 |
| 2020 | 0.37 | 1.69 | 1.18 | 2.52 | 0.79 | 1.33 | 0.96 |
| 2021 | 0.05 | 1.50 | 0.59 | 0.41 | -2.08 | 0.16 | -0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.96

- Top 1% of name-days: 50% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.39% against 1.42%).
- Against the market: long side 0.64% a year (Sharpe 0.80), short side 0.78% (Sharpe 0.95; positive = its names lagged the market); long share 45%. Raw: long 8.51%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.34% | 0.43 | 0.34 |
| mid | 40% | 0.56% | 0.71 | 0.33 |
| high | 37% | 0.52% | 0.77 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.037% | -2.6% | 1484 |
| LL@2007-11-09 | LL | 0.035% | 2.5% | 2075 |
| GME@2004-01-02 | GME | -0.033% | -2.3% | 2279 |
| CIR@2004-01-02 | CIR | -0.033% | -2.3% | 2444 |
| ASPS@2009-08-10 | ASPS | 0.031% | 2.2% | 2203 |
| CONN@2004-01-02 | CONN | -0.029% | -2.0% | 1948 |
| RUBI@2014-04-02 | MGNI | 0.028% | 2.0% | 939 |
| VRX@2004-01-02 | BHC | -0.028% | -2.0% | 2511 |
| ONCE@2015-01-30 |  | -0.028% | -1.9% | 943 |
| EHTH@2006-10-13 | EHTH | -0.027% | -1.9% | 1818 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00121 | 121.7% | 0.1468% | 1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00104 | 130.0% | 0.1350% | 0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00103 | 124.5% | 0.1279% | 0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00103 | 120.1% | -0.1233% | -0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00122 | 95.2% | -0.1166% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00039 | 295.4% | 0.1148% | 0.8% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00126 | -86.4% | 0.1090% | 0.8% | yes |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00105 | 101.1% | 0.1063% | 0.7% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00167 | 61.9% | 0.1033% | 0.7% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00145 | 70.0% | -0.1017% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 35% of the gross P&L (11% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.29% against 1.18%).
- Against the market: long side 0.55% a year (Sharpe 0.69), short side 0.63% (Sharpe 0.68; positive = its names lagged the market); long share 46%. Raw: long 8.43%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.28% | 0.35 | 0.34 |
| mid | 34% | 0.40% | 0.50 | 0.33 |
| high | 43% | 0.51% | 0.71 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LL@2007-11-09 | LL | 0.033% | 2.8% | 1983 |
| PCR@2004-01-02 | TPC | 0.031% | 2.6% | 2441 |
| HBAN@2004-01-02 | HBAN | 0.028% | 2.4% | 2460 |
| ZGNX@2010-11-23 | ZGNX | -0.027% | -2.3% | 1489 |
| LCC@2005-09-27 | AAL | 0.025% | 2.1% | 2371 |
| RUBI@2014-04-02 | MGNI | 0.024% | 2.0% | 917 |
| SPN@2004-01-02 | SPN | 0.023% | 2.0% | 1701 |
| MYOK@2015-10-29 | MYOK | 0.023% | 2.0% | 748 |
| LPI@2011-12-15 | LPI | -0.023% | -2.0% | 1490 |
| GBX@2004-01-02 | GBX | 0.023% | 1.9% | 2450 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00104 | 145.0% | 0.1504% | 1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00099 | 130.4% | -0.1294% | -1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00097 | 130.0% | 0.1255% | 1.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00148 | 83.0% | -0.1226% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00071 | 170.8% | 0.1209% | 1.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00109 | 109.7% | -0.1197% | -1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00096 | 121.7% | 0.1163% | 1.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00108 | 99.8% | 0.1081% | 0.9% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00123 | -85.4% | 0.1051% | 0.9% | yes |
| 2020-03-17 | LE@2014-04-07 | LE | -0.00164 | 60.2% | -0.0990% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.14 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **45,502**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
