# r2_fc6_sue_streak__frac12_xroa

__frac12 (state) minus its cross-sectional fit on the rank of ROA (net_income_ttm / assets): the track record beyond the level of profitability.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.41 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.63 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -21% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.97 |
| IC t-stat (Newey-West, 10 lags) | 5.93 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 5.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.74 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.58 | 0.64 |
| residual Sharpe after momentum and reversal | 0.41 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.77 |
| rank IC x 100 | 0.42 | 0.49 |
| IC t-stat | 5.93 | 6.21 |
| P&L t-stat, gross, unsmoothed | 1.82 | 2.08 |
| Sharpe, gross, best-net half-life | 0.61 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.61 | **0.41** | 0.10 | 0.04 | 0.14 |
| unsmoothed (h0) | 0.58 | 0.36 | 0.12 | 0.05 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.03 | 0.17 | 0.03 | -0.04 | 0.14 | 0.33 | -0.15 | 0.40 | -0.05 | -0.26 | -0.24 | -0.18 | -0.17 | 0.28 | 0.28 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.58 | 0.17% | 0.35% | 2.8% |
| 2 | 0.16 | 0.57 | 0.20% | 0.30% | 2.3% |
| 5 | 0.17 | 0.57 | 0.22% | 0.28% | 2.2% |
| 10 | 0.18 | 0.58 | 0.24% | 0.27% | 2.1% |
| 20 | 0.19 | 0.59 | 0.25% | 0.26% | 2.1% |
| 40 | 0.21 | 0.59 | 0.28% | 0.26% | 2.0% |
| 60 | 0.23 | 0.61 | 0.30% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.41 | 0.41 | 0.40 | 0.39 | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 | 0.41 | 0.40 | 0.39 | 0.39 | 0.39 | 0.39 | 0.39 | 0.38 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.71 | 0.72 | 0.29 | 0.94 | 0.41 | 0.72 | 0.29 |
| 2013 | 0.61 | 1.87 | 1.30 | 1.58 | 0.91 | 1.87 | 1.30 |
| 2014 | 0.30 | 0.94 | 0.49 | 1.04 | 0.49 | 0.94 | 0.49 |
| 2015 | 0.77 | 1.49 | 1.08 | 1.76 | 1.28 | 1.49 | 1.08 |
| 2016 | 0.02 | -1.50 | -1.90 | -1.40 | -1.85 | -1.50 | -1.90 |
| 2017 | 0.65 | 1.44 | 1.07 | 1.38 | 0.94 | 1.44 | 1.07 |
| 2018 | 0.42 | 1.47 | 1.11 | 1.44 | 0.98 | 1.47 | 1.11 |
| 2019 | 0.40 | 0.93 | 0.52 | 0.18 | -0.31 | 0.93 | 0.52 |
| 2020 | -0.02 | -0.02 | -0.34 | -0.02 | -0.39 | -0.02 | -0.34 |
| 2021 | 0.36 | -0.07 | -0.38 | 0.07 | -0.32 | -0.07 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.61

- Top 1% of name-days: -21% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 0.81% against 0.80%).
- Against the market: long side 0.66% a year (Sharpe 0.65), short side 0.15% (Sharpe 0.16; positive = its names lagged the market); long share 81%. Raw: long 8.52%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.13% | 0.17 | 0.29 |
| mid | 59% | 0.48% | 0.60 | 0.31 |
| high | 24% | 0.19% | 0.25 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAC@2004-01-02 | BAC | -0.074% | -9.2% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.060% | 7.5% | 2512 |
| GME@2004-01-02 | GME | -0.058% | -7.2% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.053% | 6.5% | 985 |
| TMO@2004-01-02 | TMO | 0.043% | 5.4% | 2517 |
| LSCC@2004-01-02 | LSCC | 0.041% | 5.1% | 1828 |
| APOL@2004-01-02 |  | 0.039% | 4.9% | 1294 |
| PRTA@2012-12-21 | PRTA | 0.039% | 4.8% | 1677 |
| MU@2004-01-02 | MU | -0.036% | -4.4% | 2329 |
| CVNA@2017-04-28 | CVNA | -0.034% | -4.3% | 466 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00104 | 193.5% | 0.2021% | 2.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00110 | 171.6% | -0.1892% | -2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00118 | 145.0% | 0.1714% | 2.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00169 | 101.1% | 0.1711% | 2.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00121 | 130.0% | 0.1571% | 2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00107 | 134.8% | -0.1446% | -1.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00149 | 92.4% | 0.1380% | 1.7% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00130 | 106.0% | 0.1374% | 1.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00157 | 87.3% | 0.1374% | 1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00113 | 121.7% | -0.1372% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: -18% of the gross P&L (12% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.77% against 0.77%).
- Against the market: long side 0.64% a year (Sharpe 0.63), short side 0.13% (Sharpe 0.14; positive = its names lagged the market); long share 83%. Raw: long 8.51%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.12% | 0.16 | 0.29 |
| mid | 54% | 0.41% | 0.54 | 0.31 |
| high | 31% | 0.24% | 0.31 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAC@2004-01-02 | BAC | -0.069% | -8.9% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.061% | 7.9% | 2512 |
| GME@2004-01-02 | GME | -0.052% | -6.7% | 2285 |
| TMO@2004-01-02 | TMO | 0.043% | 5.6% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.042% | 5.5% | 985 |
| APOL@2004-01-02 |  | 0.039% | 5.1% | 1294 |
| MU@2004-01-02 | MU | -0.038% | -4.9% | 2329 |
| LSCC@2004-01-02 | LSCC | 0.037% | 4.8% | 1828 |
| PRTA@2012-12-21 | PRTA | 0.036% | 4.7% | 1677 |
| CROX@2006-02-08 | CROX | 0.036% | 4.6% | 2125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00108 | 193.5% | 0.2099% | 2.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00105 | 171.6% | -0.1804% | -2.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00136 | 130.0% | 0.1763% | 2.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00119 | 145.0% | 0.1723% | 2.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00160 | 101.1% | 0.1621% | 2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00104 | 134.8% | -0.1408% | -1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1407% | 1.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00156 | 87.3% | 0.1359% | 1.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00110 | 121.7% | -0.1342% | -1.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00111 | 112.2% | -0.1250% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.54 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **31,166**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
