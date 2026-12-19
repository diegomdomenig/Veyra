# r2_ps2_rev_three_leg__1530_leg_c

Diagnostic: minus the VWAP -> close leg alone, 2^(-j/2) over the 3 newest days (d = t to 15:30).

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.16** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.92 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.21 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.44 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.36 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -1.39 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 17.5% |
| cost-model cost a year | 5.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.22% / 0.87% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 0.83 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.83 | 0.47 |
| residual Sharpe after momentum and reversal | 0.92 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 0.86 |
| rank IC x 100 | 0.18 | 0.21 |
| IC t-stat | 1.44 | 1.37 |
| P&L t-stat, gross, unsmoothed | 2.36 | 1.52 |
| Sharpe, gross, best-net half-life | 0.75 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.11 |
| best-net half-life | 20 | 10 |
| style R² | 0.58 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.16 | **0.92** | -0.03 | 0.60 | 0.61 |
| unsmoothed (h0) | 0.83 | 0.48 | 0.01 | 0.40 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.30 | 0.12 | -0.13 | 0.06 | 0.31 | -0.28 | -0.62 | -0.10 | -0.24 | 0.14 | 0.26 | 0.16 | 0.16 | -0.02 | 0.58 | -1.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.51 | 0.83 | -9.75% | 11.80% | 93.6% |
| 2 | -1.07 | 1.16 | -3.19% | 6.37% | 50.6% |
| 5 | -0.41 | 1.16 | -1.18% | 4.29% | 34.0% |
| 10 | -0.16 | 1.03 | -0.45% | 3.09% | 24.5% |
| 20 | -0.13 | 0.75 | -0.37% | 2.21% | 17.5% |
| 40 | -0.20 | 0.45 | -0.58% | 1.60% | 12.7% |
| 60 | -0.26 | 0.30 | -0.74% | 1.35% | 10.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.05 | 0.02 | 0.02 | -0.07 | -0.03 | 0.04 | -0.09 | -0.14 | -0.11 | 0.03 | 0.17 | 0.10 | 0.03 | 0.02 | 0.02 | -0.03 | -0.07 | -0.06 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.51 | 1.08 | -1.79 | -0.54 | -8.52 | 1.85 | 0.49 |
| 2013 | -0.25 | 1.50 | -2.07 | 0.41 | -8.40 | 1.05 | -0.70 |
| 2014 | -0.01 | 0.30 | -1.82 | -0.03 | -6.41 | -0.37 | -1.48 |
| 2015 | 0.61 | 1.74 | -0.27 | 1.99 | -3.59 | 0.02 | -0.91 |
| 2016 | 0.45 | 1.17 | -1.08 | 1.74 | -3.79 | 0.72 | -0.57 |
| 2017 | 0.47 | 0.32 | -2.31 | 0.94 | -6.31 | -0.20 | -1.47 |
| 2018 | 0.07 | 0.36 | -2.34 | 1.15 | -6.61 | -0.42 | -1.61 |
| 2019 | 0.33 | 1.61 | -0.80 | 0.18 | -5.96 | 1.84 | 0.62 |
| 2020 | 0.74 | 2.09 | 1.38 | 1.67 | -0.33 | 1.56 | 1.11 |
| 2021 | -0.09 | 1.46 | 0.09 | 0.36 | -3.11 | 1.13 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.16

- Top 1% of name-days: 75% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 3.35% against 3.36%).
- Against the market: long side 2.03% a year (Sharpe 1.22), short side 1.33% (Sharpe 0.99; positive = its names lagged the market); long share 60%. Raw: long 9.90%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.88% | 0.68 | 0.33 |
| mid | 45% | 1.52% | 1.24 | 0.34 |
| high | 29% | 0.96% | 0.76 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | -0.035% | -1.0% | 695 |
| PBYI@2012-10-19 | PBYI | -0.032% | -1.0% | 1951 |
| CZR@2012-02-08 |  | -0.032% | -0.9% | 1827 |
| INSM@2004-01-02 | INSM | 0.030% | 0.9% | 2055 |
| STRP@2013-08-01 |  | -0.028% | -0.8% | 565 |
| DVN@2004-01-02 | DVN | -0.028% | -0.8% | 2517 |
| TGI@2004-01-02 | TGI | 0.028% | 0.8% | 2517 |
| SIG@2004-11-16 | SIG | 0.028% | 0.8% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.028% | -0.8% | 2181 |
| GLNG@2004-01-02 | GLNG | 0.027% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00147 | 171.6% | 0.2515% | 0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00084 | 281.1% | -0.2350% | -0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00164 | 103.9% | 0.1709% | 0.5% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00360 | -41.2% | -0.1484% | -0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00104 | 140.1% | 0.1459% | 0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00095 | 151.2% | -0.1431% | -0.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00139 | 101.1% | 0.1401% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00117 | 119.6% | 0.1398% | 0.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00171 | 81.1% | -0.1387% | -0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00079 | 170.8% | 0.1343% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: 49% of the gross P&L (12% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 2.35% against 2.30%).
- Against the market: long side 1.03% a year (Sharpe 0.66), short side 1.28% (Sharpe 0.96; positive = its names lagged the market); long share 45%. Raw: long 8.91%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.96% | 0.81 | 0.33 |
| mid | 38% | 0.89% | 0.69 | 0.34 |
| high | 20% | 0.45% | 0.41 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MBI@2004-01-02 | MBI | -0.040% | -1.7% | 2517 |
| WTW@2004-01-02 | WW | -0.037% | -1.6% | 2411 |
| GME@2004-01-02 | GME | -0.034% | -1.5% | 2285 |
| MGNX@2013-10-10 | MGNX | -0.033% | -1.4% | 1742 |
| STRP@2013-08-01 |  | -0.030% | -1.3% | 564 |
| ICPT@2012-10-11 | ICPT | -0.030% | -1.3% | 2013 |
| ASPS@2009-08-10 | ASPS | -0.029% | -1.3% | 2185 |
| OMER@2009-10-08 | OMER | -0.029% | -1.3% | 1742 |
| CWEI@2004-01-02 |  | -0.026% | -1.1% | 1336 |
| RAD@2004-01-02 | RAD | -0.026% | -1.1% | 1488 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00190 | 134.8% | -0.2568% | -1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00071 | 281.1% | -0.2003% | -0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00080 | 199.7% | 0.1595% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00079 | 193.5% | 0.1527% | 0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00056 | 230.9% | -0.1293% | -0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00095 | 130.0% | -0.1233% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00071 | 168.1% | -0.1189% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00095 | 124.5% | 0.1186% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00088 | 130.4% | -0.1154% | -0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00105 | 109.7% | 0.1152% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.20 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **76,988**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
