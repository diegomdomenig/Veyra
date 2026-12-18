# r2_pm42_signed_volume_co__b1_12

Main on blocks 1-12 (no skip month, as in the paper).

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.24** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.38 / -0.41 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.23 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -173% / 13% / 38% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.66 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 2.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / -0.15% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.14 | -0.17 |
| residual Sharpe after momentum and reversal | -0.38 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.09 |
| rank IC x 100 | 0.46 | 0.52 |
| IC t-stat | 2.66 | 2.38 |
| P&L t-stat, gross, unsmoothed | -0.42 | -0.55 |
| Sharpe, gross, best-net half-life | 0.24 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.89 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.24 | **-0.38** | 0.89 | -0.03 | 0.93 |
| unsmoothed (h0) | -0.14 | -0.41 | 0.67 | -0.33 | 0.80 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.19 | 0.15 | 0.03 | -0.03 | -0.04 | 0.90 | 0.01 | 0.38 | 0.21 | -0.36 | -0.39 | -0.27 | -0.29 | 0.30 | 0.89 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.98 | -0.14 | -7.26% | 6.50% | 51.6% |
| 2 | -0.73 | -0.11 | -2.94% | 2.24% | 17.7% |
| 5 | -0.40 | -0.06 | -1.65% | 1.16% | 9.2% |
| 10 | -0.21 | 0.01 | -0.90% | 0.71% | 5.7% |
| 20 | -0.08 | 0.10 | -0.33% | 0.48% | 3.8% |
| 40 | 0.03 | 0.18 | 0.13% | 0.38% | 3.0% |
| 60 | 0.10 | 0.24 | 0.40% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.41 | 0.47 | 0.49 | 0.45 | 0.47 | 0.48 | 0.47 | 0.51 | 0.49 | 0.49 | 0.53 | 0.54 | 0.55 | 0.56 | 0.53 | 0.63 | 0.64 | 0.64 | 0.65 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.10 | -0.30 | -1.49 | -4.15 | -0.10 | -0.30 |
| 2013 | 0.21 | 0.34 | 0.09 | 0.06 | -3.30 | 0.34 | 0.09 |
| 2014 | 0.34 | -0.09 | -0.33 | 0.65 | -2.39 | -0.09 | -0.33 |
| 2015 | 1.54 | 1.34 | 1.22 | 0.99 | -0.65 | 1.34 | 1.22 |
| 2016 | -0.37 | -1.52 | -1.69 | -1.79 | -4.38 | -1.52 | -1.69 |
| 2017 | 0.68 | 0.89 | 0.73 | 1.05 | -1.25 | 0.89 | 0.73 |
| 2018 | 0.92 | 0.98 | 0.82 | 0.93 | -1.26 | 0.98 | 0.82 |
| 2019 | 0.02 | -0.78 | -0.92 | -0.91 | -2.98 | -0.78 | -0.92 |
| 2020 | 0.51 | 0.10 | 0.01 | -0.84 | -1.81 | 0.10 | 0.01 |
| 2021 | 0.76 | 1.19 | 1.05 | 0.63 | -1.46 | 1.19 | 1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.24

- Top 1% of name-days: -173% of the gross P&L (13% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.96% against 1.00%).
- Against the market: long side 1.16% a year (Sharpe 0.54), short side -0.15% (Sharpe -0.07; positive = its names lagged the market); long share 115%. Raw: long 9.02%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | -0.26% | -0.20 | 0.31 |
| mid | 76% | 0.76% | 0.44 | 0.34 |
| high | 50% | 0.50% | 0.25 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.076% | 7.7% | 985 |
| GME@2004-01-02 | GME | 0.054% | 5.4% | 2285 |
| ENPH@2012-03-30 | ENPH | 0.052% | 5.2% | 783 |
| NVDA@2004-01-02 | NVDA | 0.051% | 5.1% | 2517 |
| AMC@2013-12-18 | AMC | -0.043% | -4.3% | 1285 |
| HZNP@2011-07-28 | HZNP | 0.042% | 4.2% | 1993 |
| LSCC@2004-01-02 | LSCC | 0.041% | 4.1% | 1933 |
| RNG@2013-09-27 | RNG | 0.038% | 3.8% | 1410 |
| WLT@2004-01-02 | WLT | 0.036% | 3.6% | 670 |
| EHTH@2006-10-13 | EHTH | 0.035% | 3.5% | 1824 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00126 | 170.8% | -0.2153% | -2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00102 | 193.5% | -0.1971% | -2.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00109 | 172.2% | 0.1875% | 1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00128 | 145.0% | 0.1854% | 1.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00126 | 130.0% | -0.1641% | -1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00111 | 146.0% | -0.1622% | -1.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00125 | 124.5% | 0.1562% | 1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00110 | 134.8% | 0.1483% | 1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00111 | 130.4% | -0.1452% | -1.5% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00221 | 62.5% | 0.1382% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: 384% of the gross P&L (13% of the absolute contributions); top 10 names: -60%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.63% against -0.51%).
- Against the market: long side 0.35% a year (Sharpe 0.20), short side -0.85% (Sharpe -0.43; positive = its names lagged the market); long share -72%. Raw: long 8.21%, short -8.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | -0.47% | -0.41 | 0.32 |
| mid | -11% | 0.05% | 0.04 | 0.33 |
| high | 18% | -0.09% | -0.05 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.065% | -12.8% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.045% | -8.9% | 985 |
| PCR@2004-01-02 | TPC | -0.039% | 7.7% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.036% | -7.0% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.036% | -7.0% | 2331 |
| SAM@2004-01-02 | SAM | 0.036% | -7.0% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.032% | -6.3% | 236 |
| ZGNX@2010-11-23 | ZGNX | 0.032% | -6.3% | 1368 |
| LAD@2004-01-02 | LAD | 0.031% | -6.1% | 2394 |
| PENN@2004-01-02 | PENN | 0.031% | -6.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00171 | 172.2% | 0.2952% | -5.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00160 | 130.0% | -0.2074% | 4.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00214 | 95.2% | 0.2036% | -4.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00091 | 193.5% | 0.1761% | -3.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00143 | 108.3% | 0.1550% | -3.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00126 | 114.4% | -0.1444% | 2.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00083 | 170.8% | -0.1410% | 2.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00103 | 134.8% | 0.1395% | -2.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00104 | 130.4% | -0.1360% | 2.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00109 | 121.7% | -0.1325% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.47 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **36,178**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
