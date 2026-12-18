# r2_ps14_liq_matched_horizon_rev__1530_half

Control: the fixed 50/50 blend -(Z_2 + Z_10)/2 ending at 15:30 of t.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.47 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.89 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 13% / -4% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.03 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 2.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.90 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.97% |
| daily turnover | 14.9% |
| cost-model cost a year | 4.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.72% / 1.37% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.53 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.71 | 0.38 |
| residual Sharpe after momentum and reversal | 0.47 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.57 |
| rank IC x 100 | 0.35 | 0.38 |
| IC t-stat | 2.03 | 1.87 |
| P&L t-stat, gross, unsmoothed | 1.90 | 1.15 |
| Sharpe, gross, best-net half-life | 0.78 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.09 |
| best-net half-life | 10 | 10 |
| style R² | 0.62 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.83 | **0.47** | -0.15 | 0.85 | 0.67 |
| unsmoothed (h0) | 0.71 | 0.14 | 0.00 | 0.84 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.04 | -0.11 | 0.07 | 0.26 | -0.27 | -0.64 | -0.04 | -0.31 | 0.16 | 0.27 | 0.17 | 0.19 | -0.02 | 0.62 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.53 | 0.71 | -6.06% | 8.61% | 68.3% |
| 2 | -0.20 | 0.83 | -0.80% | 3.93% | 31.2% |
| 5 | 0.12 | 0.83 | 0.49% | 2.56% | 20.3% |
| 10 | 0.24 | 0.78 | 0.97% | 1.88% | 14.9% |
| 20 | 0.17 | 0.57 | 0.69% | 1.39% | 11.1% |
| 40 | -0.01 | 0.29 | -0.05% | 1.06% | 8.4% |
| 60 | -0.12 | 0.14 | -0.54% | 0.92% | 7.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.02 | 0.09 | 0.01 | -0.09 | -0.04 | -0.02 | 0.01 | -0.09 | -0.08 | 0.07 | 0.16 | 0.12 | -0.04 | -0.14 | -0.07 | -0.01 | -0.02 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 2.00 | 0.58 | 1.16 | -3.90 | 2.24 | 1.30 |
| 2013 | 0.18 | 0.31 | -1.31 | 0.70 | -5.09 | -0.01 | -1.11 |
| 2014 | 0.09 | -0.53 | -1.50 | -0.75 | -4.22 | -0.75 | -1.44 |
| 2015 | 0.24 | -0.38 | -1.29 | 0.18 | -3.07 | -0.63 | -1.27 |
| 2016 | 0.55 | 1.59 | 0.55 | 1.20 | -2.02 | 1.79 | 1.03 |
| 2017 | 0.82 | 1.24 | -0.08 | 1.39 | -3.43 | 1.02 | 0.09 |
| 2018 | 0.59 | 0.86 | -0.40 | 2.31 | -1.98 | 0.33 | -0.54 |
| 2019 | -0.13 | 1.26 | 0.14 | -0.72 | -4.25 | 1.83 | 1.02 |
| 2020 | 1.07 | 1.59 | 1.28 | 1.75 | 0.78 | 1.38 | 1.13 |
| 2021 | 0.05 | 0.88 | 0.28 | 0.16 | -1.67 | 1.07 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.83

- Top 1% of name-days: 70% of the gross P&L (13% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 3.44% against 3.30%).
- Against the market: long side 1.76% a year (Sharpe 0.83), short side 1.54% (Sharpe 0.79; positive = its names lagged the market); long share 53%. Raw: long 9.63%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.88% | 0.66 | 0.33 |
| mid | 39% | 1.28% | 0.85 | 0.34 |
| high | 35% | 1.14% | 0.66 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.044% | -1.3% | 2014 |
| INSM@2004-01-02 | INSM | 0.036% | 1.1% | 2055 |
| OSTK@2004-01-02 | OSTK | -0.036% | -1.1% | 2181 |
| SDRL@2010-04-15 | SDRL | -0.030% | -0.9% | 1151 |
| GME@2004-01-02 | GME | -0.029% | -0.9% | 2285 |
| AMC@2013-12-18 | AMC | -0.029% | -0.9% | 1491 |
| VECO@2004-01-02 | VECO | 0.026% | 0.8% | 2517 |
| PCR@2004-01-02 | TPC | 0.026% | 0.8% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.026% | -0.8% | 1471 |
| STRP@2013-08-01 |  | -0.025% | -0.8% | 565 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00148 | 281.1% | -0.4168% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00144 | 193.5% | -0.2786% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00149 | 134.8% | -0.2004% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00147 | 130.4% | 0.1911% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00108 | 171.6% | 0.1856% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00190 | 95.2% | -0.1811% | -0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00150 | 112.4% | -0.1687% | -0.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00210 | 74.6% | 0.1568% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00107 | 140.1% | 0.1496% | 0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00181 | -75.9% | 0.1377% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.71

- Top 1% of name-days: 35% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 2.91% against 2.80%).
- Against the market: long side 1.18% a year (Sharpe 0.56), short side 1.61% (Sharpe 0.83; positive = its names lagged the market); long share 42%. Raw: long 9.07%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.53% | 1.07 | 0.33 |
| mid | 31% | 0.87% | 0.54 | 0.34 |
| high | 14% | 0.40% | 0.26 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.064% | -2.3% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.040% | -1.4% | 2013 |
| GCO@2004-01-02 | GCO | 0.034% | 1.2% | 2517 |
| ZAGG@2009-11-10 | ZAGG | 0.033% | 1.2% | 1087 |
| CWEI@2004-01-02 |  | -0.031% | -1.1% | 1336 |
| OSTK@2004-01-02 | OSTK | -0.029% | -1.0% | 2180 |
| IPOA@2017-09-29 | SPCE | -0.027% | -0.9% | 545 |
| HOLI@2008-08-01 | HOLI | 0.026% | 0.9% | 2390 |
| KRYS@2017-09-20 | KRYS | 0.026% | 0.9% | 588 |
| GES@2004-01-02 | GES | 0.025% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00097 | 281.1% | -0.2740% | -1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00125 | 134.8% | -0.1682% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00104 | 145.0% | 0.1504% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00153 | 95.2% | -0.1460% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00047 | 295.4% | 0.1397% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00056 | 230.9% | -0.1302% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00067 | 193.5% | -0.1291% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00096 | 124.5% | 0.1197% | 0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00089 | 130.0% | -0.1159% | -0.4% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00138 | 80.4% | 0.1110% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.16 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **5,084**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
