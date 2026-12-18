# r2_lc59_flow_twin_rev__w5

Minus own 5-session residual move vs its non-SIC2 correlation twins, bars to t-1.

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.71 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.02 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 13% / 3% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.39 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.95 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 13.4% |
| cost-model cost a year | 4.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 1.05% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.85 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.86 | 0.79 |
| residual Sharpe after momentum and reversal | 0.71 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.89 |
| rank IC x 100 | -0.05 | -0.02 |
| IC t-stat | -0.39 | -0.19 |
| P&L t-stat, gross, unsmoothed | 1.95 | 1.77 |
| Sharpe, gross, best-net half-life | 0.76 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.16 |
| best-net half-life | 20 | 20 |
| style R² | 0.55 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.97 | **0.71** | -0.11 | 0.52 | 0.55 |
| unsmoothed (h0) | 0.86 | 0.36 | -0.00 | 0.61 | 0.73 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.34 | -0.03 | -0.09 | 0.07 | 0.24 | -0.44 | -0.43 | -0.07 | -0.35 | 0.20 | 0.28 | 0.19 | 0.21 | -0.07 | 0.55 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.07 | 0.86 | -5.46% | 7.47% | 59.3% |
| 2 | -0.70 | 0.96 | -1.87% | 4.17% | 33.1% |
| 5 | -0.23 | 0.97 | -0.63% | 3.00% | 23.8% |
| 10 | 0.02 | 0.93 | 0.04% | 2.26% | 18.0% |
| 20 | 0.08 | 0.76 | 0.23% | 1.69% | 13.4% |
| 40 | 0.01 | 0.51 | 0.04% | 1.28% | 10.1% |
| 60 | -0.05 | 0.37 | -0.15% | 1.10% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.01 | 0.03 | -0.01 | 0.05 | 0.00 | 0.04 | 0.05 | 0.06 | 0.00 | 0.07 | 0.02 | 0.02 | -0.03 | -0.04 | -0.05 | -0.15 | -0.24 | -0.18 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 1.95 | -0.16 | 2.34 | -3.51 | 2.60 | 1.66 |
| 2013 | 0.13 | 0.57 | -1.97 | 1.67 | -5.00 | 0.34 | -0.82 |
| 2014 | -0.36 | 0.92 | -0.99 | -0.24 | -5.08 | 0.41 | -0.64 |
| 2015 | -0.09 | -0.18 | -2.17 | 0.43 | -5.02 | -1.18 | -2.08 |
| 2016 | -0.37 | 1.49 | -0.34 | 0.21 | -4.57 | 1.49 | 0.56 |
| 2017 | 0.29 | 0.36 | -1.83 | 1.08 | -4.92 | 0.22 | -0.80 |
| 2018 | 0.16 | 0.66 | -1.29 | 1.46 | -3.77 | -0.35 | -1.17 |
| 2019 | -0.60 | 0.48 | -1.30 | -1.30 | -6.28 | 1.01 | 0.16 |
| 2020 | 0.08 | 1.30 | 0.80 | 1.53 | 0.36 | 1.20 | 0.88 |
| 2021 | 0.12 | 2.65 | 1.49 | 1.94 | -1.01 | 1.58 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.97

- Top 1% of name-days: 74% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 2.69% against 2.62%).
- Against the market: long side 1.31% a year (Sharpe 0.84), short side 1.32% (Sharpe 0.92; positive = its names lagged the market); long share 50%. Raw: long 9.17%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.27% | 0.25 | 0.33 |
| mid | 51% | 1.33% | 1.26 | 0.34 |
| high | 39% | 1.02% | 0.82 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.035% | 1.3% | 2517 |
| DSW@2005-06-29 | DBI | 0.034% | 1.3% | 2075 |
| OMER@2009-10-08 | OMER | 0.032% | 1.2% | 1503 |
| AERI@2013-10-25 | AERI | 0.032% | 1.2% | 1409 |
| MXWL@2004-01-02 | MXWL | -0.030% | -1.1% | 901 |
| MTW@2004-01-02 | MTW | 0.028% | 1.1% | 2378 |
| EROS@2013-11-13 | EROS | -0.028% | -1.1% | 946 |
| FARO@2004-01-02 | FARO | 0.027% | 1.0% | 2517 |
| INSP@2004-01-02 | BCOR | -0.027% | -1.0% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.027% | -1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00157 | 193.5% | -0.3035% | -1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00182 | 112.4% | -0.2050% | -0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00133 | 130.4% | 0.1738% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00157 | 109.7% | 0.1727% | 0.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00225 | 74.6% | 0.1675% | 0.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00092 | 172.2% | 0.1578% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00090 | 168.1% | -0.1513% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00086 | 171.6% | 0.1470% | 0.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00166 | 87.0% | 0.1442% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00151 | 95.1% | -0.1434% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: 74% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 2.26% against 2.27%).
- Against the market: long side 1.24% a year (Sharpe 0.83), short side 1.02% (Sharpe 0.74; positive = its names lagged the market); long share 55%. Raw: long 9.12%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.47% | 0.45 | 0.34 |
| mid | 47% | 1.07% | 0.95 | 0.33 |
| high | 32% | 0.72% | 0.68 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.031% | -1.4% | 2249 |
| MXWL@2004-01-02 | MXWL | -0.029% | -1.3% | 901 |
| CWEI@2004-01-02 |  | -0.028% | -1.2% | 1108 |
| SLCA@2012-02-01 | SLCA | 0.028% | 1.2% | 1643 |
| VECO@2004-01-02 | VECO | 0.028% | 1.2% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.028% | 1.2% | 1158 |
| GCO@2004-01-02 | GCO | 0.027% | 1.2% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.026% | -1.2% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.026% | 1.2% | 2390 |
| OMER@2009-10-08 | OMER | 0.026% | 1.1% | 1473 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 230.9% | 0.2112% | 0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00098 | 145.0% | 0.1426% | 0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00119 | 112.4% | -0.1339% | -0.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00145 | -87.3% | -0.1267% | -0.6% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00141 | 87.0% | 0.1230% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00110 | 109.7% | 0.1212% | 0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00147 | 81.1% | -0.1193% | -0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00080 | 146.0% | 0.1163% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00088 | 130.4% | 0.1145% | 0.5% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00132 | 82.0% | 0.1081% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | -0.01 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **8,962**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
