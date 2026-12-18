# r2_pa5_two_level_resid__lneg1

PA5 with lambda -1: fade both parts at equal z weight.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.07** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.79 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.10 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 0.91 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.34 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.78 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 13.4% |
| cost-model cost a year | 4.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / 1.08% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.99 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.04 | 0.99 |
| residual Sharpe after momentum and reversal | 0.79 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 1.03 |
| rank IC x 100 | 0.10 | 0.13 |
| IC t-stat | 0.91 | 1.05 |
| P&L t-stat, gross, unsmoothed | 2.34 | 2.15 |
| Sharpe, gross, best-net half-life | 0.90 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.22 |
| best-net half-life | 20 | 20 |
| style R² | 0.56 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.07 | **0.79** | -0.04 | 0.53 | 0.67 |
| unsmoothed (h0) | 1.04 | 0.73 | 0.00 | 0.56 | 0.77 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.34 | -0.04 | -0.10 | 0.08 | 0.25 | -0.44 | -0.46 | -0.11 | -0.31 | 0.21 | 0.31 | 0.21 | 0.23 | -0.10 | 0.56 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.18 | 1.04 | -5.23% | 7.48% | 59.3% |
| 2 | -0.78 | 1.07 | -1.88% | 4.20% | 33.4% |
| 5 | -0.25 | 1.05 | -0.63% | 3.02% | 24.0% |
| 10 | 0.08 | 1.05 | 0.21% | 2.27% | 18.1% |
| 20 | 0.19 | 0.90 | 0.52% | 1.68% | 13.4% |
| 40 | 0.12 | 0.64 | 0.35% | 1.27% | 10.1% |
| 60 | 0.01 | 0.45 | 0.03% | 1.09% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.12 | 0.04 | 0.01 | 0.01 | 0.05 | 0.08 | 0.09 | 0.05 | 0.02 | -0.02 | -0.03 | -0.09 | -0.07 | -0.02 | -0.06 | -0.13 | -0.07 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 1.72 | -1.49 | 2.48 | -3.53 | 1.77 | 0.80 |
| 2013 | 0.16 | 0.90 | -2.88 | 1.98 | -5.05 | 0.33 | -0.84 |
| 2014 | -0.10 | 1.12 | -1.68 | 0.06 | -5.14 | 0.45 | -0.68 |
| 2015 | 0.06 | 0.97 | -1.66 | 0.46 | -4.70 | -0.27 | -1.09 |
| 2016 | -0.09 | 1.17 | -1.57 | 0.54 | -3.95 | 1.81 | 0.82 |
| 2017 | 0.47 | 1.24 | -2.21 | 1.68 | -4.83 | 0.50 | -0.58 |
| 2018 | 0.22 | 1.07 | -1.96 | 1.60 | -3.86 | -0.32 | -1.19 |
| 2019 | -0.38 | 0.17 | -2.63 | -0.30 | -5.62 | 1.44 | 0.53 |
| 2020 | 0.36 | 1.54 | 0.75 | 1.86 | 0.49 | 1.42 | 1.09 |
| 2021 | 0.12 | 1.74 | 0.06 | 1.21 | -1.80 | 1.78 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.07

- Top 1% of name-days: 57% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 2.60% against 2.57%).
- Against the market: long side 1.31% a year (Sharpe 1.00), short side 1.27% (Sharpe 1.00; positive = its names lagged the market); long share 51%. Raw: long 9.18%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.36% | 0.37 | 0.33 |
| mid | 45% | 1.16% | 1.08 | 0.33 |
| high | 41% | 1.06% | 0.95 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOH@2004-01-02 | MOH | 0.034% | 1.3% | 2517 |
| ASPS@2009-08-10 | ASPS | 0.029% | 1.1% | 2101 |
| OMER@2009-10-08 | OMER | 0.027% | 1.0% | 1575 |
| SGMO@2004-01-02 | SGMO | 0.027% | 1.0% | 1682 |
| NX@2008-04-24 | NX | 0.026% | 1.0% | 2517 |
| CRC@2014-12-01 | CRC | 0.026% | 1.0% | 818 |
| MTDR@2012-02-02 | MTDR | -0.026% | -1.0% | 1763 |
| EBIX@2004-01-02 | EBIX | -0.025% | -1.0% | 2496 |
| SIG@2004-11-16 | SIG | 0.025% | 1.0% | 2496 |
| NXPI@2010-08-06 | NXPI | 0.024% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00113 | 168.1% | -0.1902% | -0.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00149 | 87.0% | 0.1296% | 0.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00173 | 74.6% | 0.1292% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00106 | 108.0% | -0.1146% | -0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00094 | 112.4% | -0.1053% | -0.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00128 | 81.1% | -0.1038% | -0.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00125 | 83.0% | 0.1036% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00085 | 119.6% | 0.1022% | 0.4% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00094 | 108.3% | 0.1014% | 0.4% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00154 | -62.2% | -0.0955% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.04

- Top 1% of name-days: 55% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.51% against 2.50%).
- Against the market: long side 1.24% a year (Sharpe 0.96), short side 1.27% (Sharpe 1.01; positive = its names lagged the market); long share 49%. Raw: long 9.11%, short -6.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.38% | 0.39 | 0.33 |
| mid | 45% | 1.13% | 1.04 | 0.33 |
| high | 40% | 1.00% | 0.95 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.031% | -1.2% | 1338 |
| GCO@2004-01-02 | GCO | 0.029% | 1.2% | 2453 |
| SGMO@2004-01-02 | SGMO | 0.027% | 1.1% | 1682 |
| MXWL@2004-01-02 | MXWL | -0.026% | -1.0% | 876 |
| Z@2011-07-20 | Z | 0.025% | 1.0% | 2158 |
| NPO@2004-01-02 | NPO | 0.025% | 1.0% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.025% | 1.0% | 1597 |
| MOH@2004-01-02 | MOH | 0.025% | 1.0% | 2517 |
| PTLA@2013-05-22 | PTLA | 0.024% | 1.0% | 1253 |
| BMRN@2004-01-02 | BMRN | 0.023% | 0.9% | 2501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00077 | 168.1% | -0.1292% | -0.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00118 | 108.3% | 0.1281% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00062 | 193.5% | 0.1204% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00091 | 119.6% | 0.1084% | 0.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00118 | 87.0% | 0.1027% | 0.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00117 | 81.1% | -0.0952% | -0.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00106 | 89.7% | -0.0949% | -0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00064 | 146.0% | 0.0939% | 0.4% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00133 | 69.6% | -0.0929% | -0.4% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00176 | -52.4% | -0.0923% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.08 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **10,614**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
