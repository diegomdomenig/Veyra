# r2_ow38_cost_basis_overhang__xlt_m4

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; __xlt, cost window 4 quarters.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.12** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.11 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.10 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 13% / 18% / 11% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.61 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.83 |
| Sharpe, net, traded one session later | 0.86 |
| Sharpe, net of the cost model ($100M) | 0.41 |
| annual return, net of 5 bps | 1.73% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / 1.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 0.79 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.95 | 0.71 |
| residual Sharpe after momentum and reversal | 1.11 | 1.00 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.78 |
| rank IC x 100 | 0.12 | 0.17 |
| IC t-stat | 1.61 | 1.98 |
| P&L t-stat, gross, unsmoothed | 3.01 | 2.25 |
| Sharpe, gross, best-net half-life | 1.12 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.83 | 0.58 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.12 | **1.11** | 0.20 | -0.03 | 0.19 |
| unsmoothed (h0) | 0.95 | 0.84 | 0.18 | 0.02 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.22 | -0.08 | 0.08 | -0.05 | -0.18 | 0.36 | 0.03 | 0.10 | 0.20 | -0.36 | -0.22 | -0.10 | -0.07 | 0.14 | 0.31 | 0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.95 | -0.24% | 2.03% | 16.1% |
| 2 | 0.38 | 0.94 | 0.81% | 0.96% | 7.7% |
| 5 | 0.50 | 0.93 | 1.07% | 0.69% | 5.5% |
| 10 | 0.61 | 0.98 | 1.31% | 0.55% | 4.3% |
| 20 | 0.72 | 1.05 | 1.54% | 0.45% | 3.6% |
| 40 | 0.79 | 1.10 | 1.68% | 0.39% | 3.1% |
| 60 | 0.83 | 1.12 | 1.73% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.13 | 0.14 | 0.12 | 0.13 | 0.13 | 0.14 | 0.13 | 0.17 | 0.18 | 0.19 | 0.15 | 0.16 | 0.17 | 0.16 | 0.16 | 0.15 | 0.14 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 0.67 | 0.33 | -0.85 | -2.13 | 0.67 | 0.33 |
| 2013 | 0.25 | 1.22 | 0.84 | 0.82 | -0.78 | 1.22 | 0.84 |
| 2014 | 0.28 | 2.80 | 2.44 | 1.49 | 0.25 | 2.80 | 2.44 |
| 2015 | -0.44 | 1.38 | 1.07 | -0.32 | -1.54 | 1.38 | 1.07 |
| 2016 | -0.34 | 0.47 | 0.16 | 1.47 | 0.31 | 0.47 | 0.16 |
| 2017 | -0.01 | 1.08 | 0.72 | 1.42 | 0.21 | 1.08 | 0.72 |
| 2018 | 0.03 | 0.63 | 0.32 | 0.43 | -0.78 | 0.63 | 0.32 |
| 2019 | 0.22 | 0.63 | 0.32 | 1.04 | -0.27 | 0.63 | 0.32 |
| 2020 | 0.91 | 1.22 | 0.98 | 2.30 | 1.59 | 1.22 | 0.98 |
| 2021 | 0.51 | 1.55 | 1.32 | 0.91 | 0.21 | 1.55 | 1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.12

- Top 1% of name-days: 13% of the gross P&L (18% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 2.20% against 2.35%).
- Against the market: long side 0.92% a year (Sharpe 0.57), short side 1.44% (Sharpe 0.61; positive = its names lagged the market); long share 39%. Raw: long 8.78%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.43% | 0.35 | 0.36 |
| mid | 49% | 1.14% | 0.94 | 0.33 |
| high | 33% | 0.77% | 0.68 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FOSL@2004-01-02 | FOSL | 0.088% | 3.8% | 2053 |
| AXSM@2015-11-19 | AXSM | -0.078% | -3.3% | 695 |
| GME@2004-01-02 | GME | 0.074% | 3.1% | 2285 |
| SDRL@2010-04-15 | SDRL | -0.068% | -2.9% | 828 |
| OMI@2004-01-02 | OMI | 0.067% | 2.8% | 2367 |
| SOLR@2008-07-24 |  | 0.064% | 2.7% | 506 |
| CWEI@2004-01-02 |  | 0.061% | 2.6% | 1340 |
| FLGT@2016-09-29 | FLGT | -0.051% | -2.2% | 442 |
| AA@2016-11-01 | AA | 0.049% | 2.1% | 544 |
| AKS@2004-01-02 | AKS | 0.049% | 2.1% | 881 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00332 | 199.7% | 0.6627% | 2.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00330 | 145.0% | -0.4785% | -2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00207 | 168.1% | -0.3486% | -1.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00314 | 109.7% | -0.3445% | -1.5% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00305 | 87.3% | -0.2659% | -1.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00359 | 70.5% | -0.2532% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00104 | 230.9% | -0.2403% | -1.0% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00251 | 86.9% | -0.2182% | -0.9% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | -0.00299 | 71.9% | -0.2149% | -0.9% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00319 | 64.9% | -0.2071% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.95

- Top 1% of name-days: -2% of the gross P&L (18% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 1.86% against 2.04%).
- Against the market: long side 0.89% a year (Sharpe 0.46), short side 1.15% (Sharpe 0.45; positive = its names lagged the market); long share 44%. Raw: long 8.78%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.46% | 0.37 | 0.36 |
| mid | 58% | 1.19% | 0.93 | 0.33 |
| high | 19% | 0.38% | 0.31 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLDM@2011-02-10 | FLDM | 0.083% | 4.1% | 881 |
| FOSL@2004-01-02 | FOSL | 0.077% | 3.8% | 2053 |
| AMC@2013-12-18 | AMC | 0.064% | 3.2% | 1057 |
| ADS@2004-01-02 | ADS | 0.064% | 3.1% | 2517 |
| MDP@2004-01-02 |  | 0.055% | 2.7% | 2498 |
| SAGE@2014-07-18 | SAGE | 0.055% | 2.7% | 1118 |
| SGMS@2004-01-02 | SGMS | -0.054% | -2.6% | 2517 |
| PLAY@2014-10-10 | PLAY | 0.051% | 2.5% | 1063 |
| LORL@2005-12-08 | LORL | -0.050% | -2.4% | 2390 |
| AA@2016-11-01 | AA | 0.049% | 2.4% | 544 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00222 | 199.7% | 0.4434% | 2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00213 | 168.1% | -0.3582% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00226 | 145.0% | -0.3277% | -1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00207 | 151.2% | 0.3125% | 1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00210 | 146.0% | 0.3069% | 1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00222 | 130.0% | 0.2892% | 1.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00243 | 103.9% | -0.2529% | -1.2% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00283 | -86.4% | 0.2442% | 1.2% | yes |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00220 | 109.7% | -0.2408% | -1.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00245 | 96.0% | -0.2350% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.12 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **36,822**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
