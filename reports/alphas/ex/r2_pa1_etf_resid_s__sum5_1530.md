# r2_pa1_etf_resid_s__sum5_1530

Minus the 4 last full-day ETF residuals plus the residual to 15:30 of t, over sd x sqrt 5.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.51 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.02 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 13% / -0% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 1.89 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.84 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 13.3% |
| cost-model cost a year | 4.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.49% / 0.89% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.77 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.69 | 0.58 |
| residual Sharpe after momentum and reversal | 0.51 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.84 |
| rank IC x 100 | 0.25 | 0.26 |
| IC t-stat | 1.89 | 1.76 |
| P&L t-stat, gross, unsmoothed | 1.84 | 1.63 |
| Sharpe, gross, best-net half-life | 0.89 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.20 |
| best-net half-life | 40 | 60 |
| style R² | 0.51 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.95 | **0.51** | 0.10 | 0.60 | 0.65 |
| unsmoothed (h0) | 0.69 | 0.07 | 0.09 | 0.64 | 0.64 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.32 | 0.10 | -0.09 | 0.04 | 0.21 | 0.08 | -0.67 | 0.12 | -0.16 | -0.03 | 0.12 | 0.03 | 0.02 | 0.09 | 0.51 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.94 | 0.69 | -5.90% | 7.74% | 61.4% |
| 2 | -0.65 | 0.81 | -2.00% | 4.21% | 33.4% |
| 5 | -0.21 | 0.90 | -0.62% | 3.05% | 24.2% |
| 10 | 0.03 | 0.95 | 0.09% | 2.39% | 19.0% |
| 20 | 0.15 | 0.95 | 0.41% | 1.95% | 15.5% |
| 40 | 0.17 | 0.89 | 0.46% | 1.67% | 13.3% |
| 60 | 0.17 | 0.84 | 0.46% | 1.56% | 12.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.01 | 0.05 | 0.09 | 0.08 | 0.08 | 0.07 | 0.12 | 0.10 | 0.14 | 0.11 | 0.12 | 0.12 | 0.12 | 0.07 | 0.09 | 0.15 | 0.04 | -0.08 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 1.14 | -0.77 | 0.52 | -5.34 | 2.09 | 1.01 |
| 2013 | 0.28 | 0.45 | -1.73 | 1.12 | -5.55 | 0.09 | -1.31 |
| 2014 | 0.16 | 0.74 | -0.61 | 0.64 | -3.77 | -0.26 | -1.14 |
| 2015 | 0.61 | 0.65 | -0.99 | 1.60 | -3.32 | -0.43 | -1.46 |
| 2016 | 0.11 | 0.99 | -0.42 | 0.83 | -3.48 | 1.19 | 0.18 |
| 2017 | 0.57 | 1.39 | -0.68 | 1.24 | -5.69 | 1.73 | 0.41 |
| 2018 | 0.50 | 1.49 | -0.24 | 2.15 | -2.65 | 0.28 | -0.89 |
| 2019 | -0.48 | 0.70 | -0.75 | -1.03 | -4.95 | 1.68 | 0.61 |
| 2020 | 0.62 | 1.41 | 1.02 | 1.33 | 0.24 | 1.28 | 0.95 |
| 2021 | 0.20 | 1.61 | 0.86 | 0.11 | -2.13 | 1.61 | 1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.95

- Top 1% of name-days: 52% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 2.81% against 2.73%).
- Against the market: long side 1.52% a year (Sharpe 1.02), short side 1.21% (Sharpe 0.82; positive = its names lagged the market); long share 56%. Raw: long 9.36%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.62% | 0.54 | 0.33 |
| mid | 43% | 1.19% | 1.06 | 0.33 |
| high | 34% | 0.92% | 0.70 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BTE@2006-03-27 | BTE | -0.028% | -1.0% | 984 |
| STRP@2013-08-01 |  | -0.027% | -1.0% | 565 |
| OPK@2007-06-13 | OPK | -0.026% | -1.0% | 1321 |
| WDR@2004-01-02 | WDR | 0.026% | 0.9% | 2279 |
| INGN@2014-02-14 | INGN | -0.025% | -0.9% | 1616 |
| DSW@2005-06-29 | DBI | 0.025% | 0.9% | 2075 |
| NVTA@2015-02-12 | NVTA | -0.024% | -0.9% | 819 |
| HP@2004-01-02 | HP | 0.024% | 0.9% | 2517 |
| INSM@2004-01-02 | INSM | 0.024% | 0.9% | 2055 |
| MAXR@2017-10-10 | MAXR | 0.024% | 0.9% | 756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00112 | 229.0% | -0.2554% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00163 | 140.1% | 0.2291% | 0.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00245 | 85.8% | -0.2106% | -0.8% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00207 | -91.8% | 0.1903% | 0.7% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00140 | 112.4% | -0.1572% | -0.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00141 | 110.5% | 0.1560% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00074 | 193.5% | -0.1424% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00117 | 112.2% | -0.1317% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00074 | 168.1% | -0.1242% | -0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00072 | 170.8% | 0.1234% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 27% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 2.10% against 2.08%).
- Against the market: long side 0.96% a year (Sharpe 0.61), short side 1.12% (Sharpe 0.72; positive = its names lagged the market); long share 46%. Raw: long 8.82%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 1.28% | 1.03 | 0.33 |
| mid | 35% | 0.73% | 0.58 | 0.33 |
| high | 4% | 0.08% | 0.06 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.034% | -1.6% | 1336 |
| GCO@2004-01-02 | GCO | 0.030% | 1.5% | 2517 |
| IDIX@2004-07-22 | IDIX | -0.029% | -1.4% | 268 |
| NAHC@2005-04-21 | HOLI | 0.026% | 1.3% | 2390 |
| RAD@2004-01-02 | RAD | -0.026% | -1.2% | 1488 |
| KOP@2006-02-01 | KOP | 0.025% | 1.2% | 2496 |
| SUPN@2012-05-01 | SUPN | 0.024% | 1.1% | 1638 |
| MBI@2004-01-02 | MBI | -0.023% | -1.1% | 2517 |
| HZNP@2011-07-28 | HZNP | 0.023% | 1.1% | 1988 |
| IPOA@2017-09-29 | SPCE | -0.022% | -1.1% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00093 | 229.0% | -0.2141% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00076 | 193.5% | 0.1469% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00046 | 295.4% | 0.1348% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1343% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00102 | 121.7% | 0.1246% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00094 | 130.0% | -0.1225% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00100 | 119.6% | 0.1195% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00069 | 170.8% | 0.1178% | 0.6% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00060 | 188.8% | -0.1131% | -0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00105 | 99.8% | 0.1052% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.08 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **1,248**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
