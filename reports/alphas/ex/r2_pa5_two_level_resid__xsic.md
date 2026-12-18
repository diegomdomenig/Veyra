# r2_pa5_two_level_resid__xsic

PA5 with the local factor from cluster members outside the stock's sic2 (themes industry neutralisation does not remove).

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.13 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.26 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 12% / 3% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.37 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.29 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 13.1% |
| cost-model cost a year | 3.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.31% / 0.86% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 1.00 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 1.04 | 0.93 |
| residual Sharpe after momentum and reversal | 1.13 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 1.04 |
| rank IC x 100 | -0.04 | -0.04 |
| IC t-stat | -0.37 | -0.31 |
| P&L t-stat, gross, unsmoothed | 2.29 | 1.99 |
| Sharpe, gross, best-net half-life | 0.86 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.13 |
| best-net half-life | 20 | 20 |
| style R² | 0.57 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.22 | **1.13** | -0.12 | 0.42 | 0.54 |
| unsmoothed (h0) | 1.04 | 0.73 | -0.02 | 0.49 | 0.71 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.35 | -0.02 | -0.11 | 0.06 | 0.23 | -0.48 | -0.45 | -0.12 | -0.30 | 0.22 | 0.30 | 0.20 | 0.20 | -0.09 | 0.57 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.52 | 1.04 | -5.48% | 7.50% | 59.5% |
| 2 | -0.81 | 1.20 | -1.79% | 4.20% | 33.3% |
| 5 | -0.20 | 1.22 | -0.47% | 3.01% | 23.9% |
| 10 | 0.07 | 1.14 | 0.18% | 2.28% | 18.1% |
| 20 | 0.11 | 0.86 | 0.28% | 1.65% | 13.1% |
| 40 | 0.03 | 0.59 | 0.09% | 1.24% | 9.9% |
| 60 | 0.01 | 0.47 | 0.02% | 1.06% | 8.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.01 | 0.01 | -0.01 | -0.02 | -0.04 | 0.03 | 0.08 | 0.09 | 0.08 | 0.09 | 0.05 | 0.02 | -0.00 | -0.05 | -0.03 | -0.12 | -0.21 | -0.17 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 2.60 | 0.32 | 3.19 | -3.48 | 2.73 | 1.73 |
| 2013 | -0.08 | 0.76 | -1.86 | 0.97 | -6.52 | 0.35 | -0.83 |
| 2014 | 0.08 | 1.81 | -0.42 | 1.11 | -4.45 | 1.29 | 0.03 |
| 2015 | -0.03 | 0.25 | -1.71 | 1.12 | -4.42 | -0.79 | -1.68 |
| 2016 | -0.48 | 2.13 | 0.15 | -0.56 | -6.05 | 2.71 | 1.75 |
| 2017 | 0.17 | 0.27 | -2.28 | 1.17 | -5.66 | -0.11 | -1.28 |
| 2018 | 0.14 | 0.28 | -1.91 | 1.96 | -3.94 | -0.99 | -1.95 |
| 2019 | -0.61 | 1.19 | -0.91 | -0.83 | -6.42 | 1.65 | 0.68 |
| 2020 | 0.02 | 1.77 | 1.15 | 1.80 | 0.31 | 1.21 | 0.86 |
| 2021 | -0.06 | 1.87 | 0.55 | 1.37 | -1.96 | 0.98 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.22

- Top 1% of name-days: 75% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 2.81% against 2.80%).
- Against the market: long side 1.61% a year (Sharpe 1.26), short side 1.19% (Sharpe 0.99; positive = its names lagged the market); long share 57%. Raw: long 9.48%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.42% | 0.45 | 0.33 |
| mid | 44% | 1.22% | 1.16 | 0.33 |
| high | 41% | 1.15% | 1.12 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.040% | 1.4% | 1394 |
| GLNG@2004-01-02 | GLNG | 0.034% | 1.2% | 2443 |
| INSM@2004-01-02 | INSM | 0.033% | 1.2% | 1917 |
| PCR@2004-01-02 | TPC | 0.031% | 1.1% | 2502 |
| BTE@2006-03-27 | BTE | -0.028% | -1.0% | 928 |
| NSI@2004-05-11 | NTRI | -0.028% | -1.0% | 1754 |
| SPWRA@2008-09-30 | SPWR | 0.027% | 1.0% | 2183 |
| INSP@2004-01-02 | BCOR | -0.025% | -0.9% | 2431 |
| MOV@2004-01-02 | MOV | 0.025% | 0.9% | 2502 |
| ARIA@2004-01-02 | ARIA | -0.024% | -0.9% | 1204 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00174 | 130.4% | 0.2268% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00123 | 170.8% | 0.2101% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1876% | -0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00155 | 112.4% | -0.1746% | -0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00129 | 124.5% | 0.1611% | 0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00200 | 74.6% | 0.1491% | 0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00188 | -75.9% | 0.1425% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00058 | 230.9% | 0.1334% | 0.5% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00157 | 78.7% | -0.1237% | -0.4% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | -0.00151 | 72.9% | -0.1101% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.04

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.25% against 2.26%).
- Against the market: long side 1.37% a year (Sharpe 1.15), short side 0.89% (Sharpe 0.77; positive = its names lagged the market); long share 61%. Raw: long 9.25%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.48% | 0.52 | 0.33 |
| mid | 34% | 0.76% | 0.72 | 0.33 |
| high | 45% | 1.02% | 1.08 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.038% | 1.7% | 2403 |
| CWEI@2004-01-02 |  | -0.032% | -1.4% | 1338 |
| MGNX@2013-10-10 | MGNX | 0.032% | 1.4% | 1374 |
| WATT@2014-03-28 | WATT | 0.029% | 1.3% | 541 |
| GCA@2005-09-23 | EVRI | 0.029% | 1.3% | 841 |
| CHRS@2014-11-06 | CHRS | 0.028% | 1.3% | 1336 |
| BAS@2005-12-09 | BAS | 0.028% | 1.2% | 1254 |
| CLR@2007-05-15 | CLR | 0.028% | 1.2% | 2428 |
| HOLI@2008-08-01 | HOLI | 0.027% | 1.2% | 2365 |
| GCO@2004-01-02 | GCO | 0.027% | 1.2% | 2453 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00111 | 170.8% | 0.1892% | 0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00112 | 168.1% | 0.1877% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00102 | 130.4% | 0.1324% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00054 | 230.9% | 0.1251% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00097 | 121.7% | 0.1181% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00057 | 193.5% | 0.1104% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00088 | 119.6% | 0.1057% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00093 | 112.2% | -0.1045% | -0.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00119 | -87.3% | -0.1036% | -0.5% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00082 | 120.1% | -0.0981% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.05 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **5,686**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
