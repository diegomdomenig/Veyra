# r2_fc6_sue_streak__frac12_sg

__frac12 + 0.5 x sign(latest SUE): the share of the last 12 quarters whose surprise has the current one's sign, signed (a run that need not be unbroken).

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.31 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -124% / 13% / 8% |
| rank IC (1 session ahead), mean | 0.0070 |
| IC information ratio, annualised | 2.60 |
| IC t-stat (Newey-West, 10 lags) | 7.96 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0070 / 7.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.30 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.30 |
| residual Sharpe after momentum and reversal | 0.31 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.37 |
| rank IC x 100 | 0.70 | 0.89 |
| IC t-stat | 7.96 | 7.37 |
| P&L t-stat, gross, unsmoothed | 1.57 | 0.92 |
| Sharpe, gross, best-net half-life | 0.50 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.31** | 0.19 | 0.02 | 0.29 |
| unsmoothed (h0) | 0.47 | 0.24 | 0.22 | 0.03 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.12 | -0.04 | 0.05 | -0.03 | -0.03 | 0.48 | -0.07 | 0.28 | 0.14 | -0.19 | -0.25 | 0.10 | -0.13 | 0.28 | 0.40 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.47 | -0.41% | 0.90% | 7.2% |
| 2 | -0.24 | 0.28 | -0.38% | 0.58% | 4.6% |
| 5 | -0.22 | 0.23 | -0.34% | 0.45% | 3.6% |
| 10 | -0.08 | 0.31 | -0.13% | 0.37% | 3.0% |
| 20 | -0.00 | 0.37 | -0.00% | 0.34% | 2.7% |
| 40 | 0.09 | 0.44 | 0.14% | 0.31% | 2.5% |
| 60 | 0.15 | 0.50 | 0.24% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.70 | 0.64 | 0.62 | 0.60 | 0.56 | 0.57 | 0.57 | 0.56 | 0.55 | 0.55 | 0.55 | 0.55 | 0.56 | 0.53 | 0.52 | 0.51 | 0.51 | 0.51 | 0.48 | 0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.14 | 0.89 | 0.49 | 1.49 | 0.62 | 0.89 | 0.49 |
| 2013 | 0.70 | 0.88 | 0.37 | 0.21 | -0.92 | 0.88 | 0.37 |
| 2014 | 0.48 | 0.25 | -0.20 | -0.58 | -1.71 | 0.25 | -0.20 |
| 2015 | 1.42 | 2.02 | 1.67 | 2.37 | 1.60 | 2.02 | 1.67 |
| 2016 | 0.53 | -0.88 | -1.21 | 0.09 | -0.69 | -0.88 | -1.21 |
| 2017 | 1.45 | 0.93 | 0.57 | 2.51 | 1.65 | 0.93 | 0.57 |
| 2018 | 0.27 | 0.61 | 0.25 | 0.10 | -0.85 | 0.61 | 0.25 |
| 2019 | 0.07 | -0.75 | -1.13 | -1.32 | -2.22 | -0.75 | -1.13 |
| 2020 | 0.01 | -0.48 | -0.76 | -1.03 | -1.44 | -0.48 | -0.76 |
| 2021 | 0.97 | 1.96 | 1.67 | 1.97 | 1.33 | 1.96 | 1.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: -124% of the gross P&L (13% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.83% against 0.79%).
- Against the market: long side 0.78% a year (Sharpe 0.65), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 8.64%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.23% | 0.28 | 0.29 |
| mid | 48% | 0.38% | 0.43 | 0.32 |
| high | 22% | 0.17% | 0.17 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAC@2004-01-02 | BAC | -0.057% | -7.3% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.052% | 6.6% | 2512 |
| CRM@2004-06-23 | CRM | -0.050% | -6.4% | 2517 |
| GMCR@2004-01-02 |  | 0.044% | 5.7% | 920 |
| AMZN@2004-01-02 | AMZN | -0.043% | -5.5% | 2517 |
| W@2014-10-02 | W | -0.042% | -5.4% | 1295 |
| MTD@2004-01-02 | MTD | 0.041% | 5.2% | 2373 |
| CROX@2006-02-08 | CROX | 0.040% | 5.1% | 2125 |
| PAYC@2014-04-15 | PAYC | 0.040% | 5.1% | 1426 |
| APOL@2004-01-02 |  | 0.038% | 4.9% | 1294 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00138 | 171.6% | -0.2373% | -3.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00134 | 145.0% | 0.1943% | 2.5% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00207 | 87.3% | 0.1807% | 2.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00124 | 130.0% | 0.1606% | 2.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00135 | 112.2% | -0.1509% | -1.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00155 | 91.1% | 0.1415% | 1.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00115 | 121.7% | -0.1398% | -1.8% |  |
| 2012-07-06 | INFA@2004-01-02 | INFA | 0.00487 | -27.6% | -0.1345% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00066 | 193.5% | 0.1286% | 1.6% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00215 | 58.7% | 0.1258% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: -150% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.81% against 0.75%).
- Against the market: long side 0.70% a year (Sharpe 0.58), short side 0.04% (Sharpe 0.04; positive = its names lagged the market); long share 95%. Raw: long 8.58%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.25% | 0.32 | 0.29 |
| mid | 17% | 0.13% | 0.15 | 0.32 |
| high | 50% | 0.37% | 0.39 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.044% | 5.9% | 2364 |
| W@2014-10-02 | W | -0.043% | -5.8% | 1182 |
| CRM@2004-06-23 | CRM | -0.037% | -4.9% | 2363 |
| MSTR@2004-01-02 | MSTR | -0.035% | -4.7% | 2081 |
| UBNT@2011-10-14 | UI | 0.035% | 4.6% | 1933 |
| CROX@2006-02-08 | CROX | 0.033% | 4.4% | 1915 |
| AMZN@2004-01-02 | AMZN | -0.032% | -4.3% | 2388 |
| BE@2018-07-25 | BE | 0.032% | 4.2% | 390 |
| FIVE@2012-07-19 | FIVE | 0.032% | 4.2% | 1758 |
| PAYC@2014-04-15 | PAYC | 0.032% | 4.2% | 1347 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00096 | 295.4% | -0.2842% | -3.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00115 | 171.6% | -0.1975% | -2.6% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.01000 | 18.8% | -0.1878% | -2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 230.9% | 0.1831% | 2.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00130 | 130.0% | 0.1691% | 2.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00133 | 120.1% | -0.1601% | -2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00081 | 193.5% | 0.1563% | 2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00107 | 145.0% | 0.1546% | 2.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00158 | 87.3% | 0.1380% | 1.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00120 | 112.2% | -0.1344% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.65 | 0.79 |

## Trials

Trials in this window, every evaluation counted: **30,886**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
