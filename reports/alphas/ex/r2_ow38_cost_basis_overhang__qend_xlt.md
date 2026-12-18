# r2_ow38_cost_basis_overhang__qend_xlt

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; quarter-end gain, resid as __xlt.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.91 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.87 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 16% / -20% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.82 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.80% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.60.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.61 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | 0.81 | 0.59 |
| residual Sharpe after momentum and reversal | 0.91 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.71 |
| rank IC x 100 | 0.14 | 0.34 |
| IC t-stat | 1.82 | 3.29 |
| P&L t-stat, gross, unsmoothed | 2.43 | 1.63 |
| Sharpe, gross, best-net half-life | 0.83 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.31 |
| best-net half-life | 60 | 10 |
| style R² | 0.20 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.83 | **0.91** | -0.08 | 0.01 | 0.04 |
| unsmoothed (h0) | 0.81 | 0.73 | -0.04 | 0.09 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.07 | -0.19 | 0.03 | 0.03 | -0.30 | -0.21 | -0.02 | -0.02 | 0.01 | -0.06 | 0.04 | 0.14 | 0.06 | -0.08 | 0.20 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.81 | -0.07% | 1.43% | 11.3% |
| 2 | 0.31 | 0.82 | 0.59% | 0.74% | 5.8% |
| 5 | 0.37 | 0.80 | 0.71% | 0.56% | 4.4% |
| 10 | 0.39 | 0.77 | 0.73% | 0.46% | 3.7% |
| 20 | 0.40 | 0.75 | 0.74% | 0.39% | 3.1% |
| 40 | 0.48 | 0.82 | 0.86% | 0.34% | 2.7% |
| 60 | 0.50 | 0.83 | 0.87% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.16 | 0.15 | 0.16 | 0.18 | 0.18 | 0.19 | 0.18 | 0.17 | 0.16 | 0.17 | 0.16 | 0.18 | 0.19 | 0.19 | 0.20 | 0.20 | 0.21 | 0.22 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.65 | 0.26 | 0.31 | -0.75 | 0.65 | 0.26 |
| 2013 | 0.10 | 0.51 | 0.10 | 0.62 | -0.51 | 0.51 | 0.10 |
| 2014 | 0.09 | 0.83 | 0.43 | 0.34 | -0.63 | 0.83 | 0.43 |
| 2015 | 0.42 | 1.61 | 1.26 | 1.65 | 0.73 | 1.61 | 1.26 |
| 2016 | -0.09 | 1.81 | 1.47 | 0.89 | 0.04 | 1.81 | 1.47 |
| 2017 | -0.25 | 0.61 | 0.26 | 0.22 | -0.74 | 0.61 | 0.26 |
| 2018 | 0.18 | 0.27 | -0.10 | 0.32 | -0.63 | 0.27 | -0.10 |
| 2019 | 0.43 | 1.31 | 0.94 | 1.01 | 0.05 | 1.31 | 0.94 |
| 2020 | 0.02 | -0.23 | -0.50 | 0.61 | -0.05 | -0.23 | -0.50 |
| 2021 | 0.52 | 1.42 | 1.15 | 1.91 | 1.27 | 1.42 | 1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.83

- Top 1% of name-days: 31% of the gross P&L (16% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.44% against 1.44%).
- Against the market: long side 0.62% a year (Sharpe 0.48), short side 0.80% (Sharpe 0.54; positive = its names lagged the market); long share 43%. Raw: long 8.49%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.81% | 0.75 | 0.36 |
| mid | 41% | 0.59% | 0.60 | 0.33 |
| high | 3% | 0.04% | 0.04 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | -0.092% | -6.4% | 862 |
| NVAX@2004-01-02 | NVAX | -0.078% | -5.4% | 985 |
| CPE@2004-01-02 | CPE | 0.066% | 4.6% | 1426 |
| BLUE@2013-06-19 | BLUE | -0.065% | -4.5% | 1394 |
| ENDP@2004-01-02 | ENDP | 0.065% | 4.5% | 1948 |
| AMD@2004-01-02 | AMD | -0.062% | -4.3% | 1532 |
| SDRL@2010-04-15 | SDRL | -0.061% | -4.2% | 828 |
| BCEI@2011-12-15 |  | -0.056% | -3.9% | 1075 |
| CVI@2007-10-23 | CVI | -0.050% | -3.5% | 2517 |
| ARIA@2004-01-02 |  | 0.050% | 3.4% | 1257 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00240 | 199.7% | -0.4787% | -3.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00274 | 140.1% | -0.3839% | -2.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00275 | 108.0% | 0.2975% | 2.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00223 | 109.7% | 0.2450% | 1.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00174 | 130.0% | 0.2261% | 1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00138 | 151.2% | -0.2092% | -1.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00184 | 112.2% | 0.2065% | 1.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00217 | 91.1% | -0.1974% | -1.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00215 | 87.7% | 0.1889% | 1.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00274 | 68.6% | -0.1879% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.81

- Top 1% of name-days: 51% of the gross P&L (16% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.66% against 1.61%).
- Against the market: long side 0.73% a year (Sharpe 0.44), short side 0.88% (Sharpe 0.52; positive = its names lagged the market); long share 45%. Raw: long 8.61%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.69% | 0.62 | 0.36 |
| mid | 50% | 0.80% | 0.70 | 0.33 |
| high | 7% | 0.11% | 0.11 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.081% | -5.0% | 985 |
| ENPH@2012-03-30 | ENPH | -0.075% | -4.7% | 862 |
| SIG@2004-11-16 | SIG | 0.064% | 4.0% | 2517 |
| OLG@2004-01-02 | BRS | 0.056% | 3.5% | 1742 |
| SDRL@2010-04-15 | SDRL | -0.055% | -3.4% | 828 |
| ENDP@2004-01-02 | ENDP | 0.052% | 3.2% | 1948 |
| PLCE@2004-01-02 | PLCE | 0.052% | 3.2% | 2517 |
| AMD@2004-01-02 | AMD | -0.048% | -3.0% | 1532 |
| BLUE@2013-06-19 | BLUE | -0.047% | -2.9% | 1394 |
| ATRA@2014-10-16 | ATRA | -0.047% | -2.9% | 1059 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00205 | 193.5% | -0.3961% | -2.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00194 | 199.7% | -0.3866% | -2.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00241 | 140.1% | -0.3374% | -2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00228 | 146.0% | 0.3332% | 2.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00246 | 130.0% | 0.3199% | 2.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00237 | 108.0% | 0.2562% | 1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00177 | 145.0% | -0.2562% | -1.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00228 | 112.2% | 0.2560% | 1.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00212 | 109.7% | -0.2324% | -1.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00223 | 96.0% | -0.2137% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.09 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **37,144**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
