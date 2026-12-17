# r2_pm10_jump_mom__thr4

Higher jump threshold: 4 sigma.

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.17 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.27 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 15% / 41% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.61 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 56% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.26 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.07 | -0.08 |
| residual Sharpe after momentum and reversal | 0.17 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.21 |
| rank IC x 100 | -0.06 | 0.03 |
| IC t-stat | -0.61 | 0.29 |
| P&L t-stat, gross, unsmoothed | 0.20 | -0.25 |
| Sharpe, gross, best-net half-life | 0.35 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.57 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.35 | **0.17** | 0.37 | -0.04 | 0.54 |
| unsmoothed (h0) | 0.07 | 0.19 | 0.22 | -0.20 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.15 | 0.20 | -0.01 | 0.01 | 0.03 | 0.70 | 0.04 | 0.21 | 0.16 | -0.23 | -0.29 | -0.29 | -0.15 | 0.17 | 0.57 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.07 | -1.03% | 0.94% | 7.4% |
| 2 | -0.41 | 0.03 | -0.88% | 0.70% | 5.5% |
| 5 | -0.35 | 0.06 | -0.73% | 0.60% | 4.8% |
| 10 | -0.23 | 0.14 | -0.49% | 0.54% | 4.3% |
| 20 | -0.11 | 0.23 | -0.24% | 0.47% | 3.7% |
| 40 | 0.03 | 0.32 | 0.06% | 0.41% | 3.2% |
| 60 | 0.07 | 0.35 | 0.17% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.06 | -0.06 | -0.07 | -0.08 | -0.08 | -0.06 | -0.03 | -0.05 | -0.04 | -0.05 | -0.05 | -0.04 | -0.06 | -0.07 | -0.06 | -0.06 | -0.04 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 0.64 | 0.37 | 0.25 | -0.34 | 0.64 | 0.37 |
| 2013 | 0.08 | 0.99 | 0.63 | 1.44 | 0.73 | 0.99 | 0.63 |
| 2014 | -0.04 | 0.49 | 0.14 | 0.47 | -0.16 | 0.49 | 0.14 |
| 2015 | 0.20 | 0.30 | 0.05 | 0.69 | 0.13 | 0.30 | 0.05 |
| 2016 | -0.35 | -2.06 | -2.38 | -1.09 | -1.74 | -2.06 | -2.38 |
| 2017 | 0.12 | 0.97 | 0.69 | 1.27 | 0.59 | 0.97 | 0.69 |
| 2018 | 0.15 | 0.99 | 0.72 | 0.68 | 0.04 | 0.99 | 0.72 |
| 2019 | -0.59 | -0.77 | -1.06 | -0.82 | -1.47 | -0.77 | -1.06 |
| 2020 | -0.56 | 0.06 | -0.17 | -1.14 | -1.50 | 0.06 | -0.17 |
| 2021 | 0.51 | 1.75 | 1.49 | 0.66 | 0.14 | 1.75 | 1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.35

- Top 1% of name-days: 7% of the gross P&L (15% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.59% against 0.80%).
- Against the market: long side 0.59% a year (Sharpe 0.39), short side 0.26% (Sharpe 0.20; positive = its names lagged the market); long share 69%. Raw: long 8.39%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.09% | 0.09 | 0.34 |
| mid | 55% | 0.44% | 0.37 | 0.34 |
| high | 34% | 0.27% | 0.22 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.103% | 12.9% | 2285 |
| PBYI@2012-10-19 | PBYI | -0.069% | -8.7% | 1972 |
| INHX@2004-06-04 |  | 0.064% | 8.0% | 40 |
| PRTA@2012-12-21 | PRTA | 0.055% | 6.9% | 1932 |
| OMI@2004-01-02 | OMI | 0.053% | 6.6% | 2367 |
| AVII@2004-01-02 | SRPT | 0.049% | 6.2% | 2328 |
| DFNS@2020-03-23 | IRNT | -0.045% | -5.6% | 42 |
| MOXC@2016-11-15 | MOXC | 0.041% | 5.1% | 85 |
| PLUG@2004-01-02 | PLUG | 0.040% | 5.0% | 442 |
| MSTR@2004-01-02 | MSTR | 0.039% | 4.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00426 | 199.7% | 0.8502% | 10.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00431 | 140.1% | 0.6034% | 7.6% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00454 | 61.9% | 0.2808% | 3.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00093 | 295.4% | -0.2751% | -3.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00225 | 103.9% | 0.2340% | 2.9% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00285 | 76.3% | -0.2178% | -2.7% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00344 | 61.9% | 0.2129% | 2.7% |  |
| 2013-12-05 | PBYI@2012-10-19 | PBYI | -0.00267 | 68.1% | -0.1818% | -2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00133 | 134.8% | 0.1794% | 2.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00200 | 87.3% | 0.1744% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: 38% of the gross P&L (16% of the absolute contributions); top 10 names: -33%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.00% against 0.16%).
- Against the market: long side 0.23% a year (Sharpe 0.17), short side -0.07% (Sharpe -0.04; positive = its names lagged the market); long share 141%. Raw: long 8.06%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.12% | 0.12 | 0.32 |
| mid | 120% | 0.19% | 0.18 | 0.35 |
| high | -94% | -0.15% | -0.13 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.084% | 53.8% | 2285 |
| CD@2004-01-02 | CAR | -0.051% | -32.9% | 2517 |
| IRTC@2016-10-20 | IRTC | 0.051% | 32.6% | 1048 |
| PBYI@2012-10-19 | PBYI | -0.049% | -31.3% | 1972 |
| APA@2004-01-02 | APA | -0.048% | -30.7% | 2496 |
| INHX@2004-06-04 |  | 0.045% | 29.0% | 40 |
| RETA@2016-05-26 | RETA | -0.042% | -26.7% | 838 |
| TGI@2004-01-02 | TGI | -0.041% | -26.3% | 2517 |
| CZR@2004-01-06 | CZR | -0.040% | -26.0% | 2162 |
| PRTA@2012-12-21 | PRTA | 0.040% | 25.8% | 1932 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00257 | 199.7% | 0.5138% | 33.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00306 | 140.1% | 0.4290% | 27.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00348 | 103.9% | 0.3620% | 23.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00108 | 295.4% | -0.3180% | -20.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00155 | 170.8% | -0.2648% | -17.0% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.00359 | 52.7% | 0.1890% | 12.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00204 | 87.0% | -0.1775% | -11.4% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00288 | -60.0% | -0.1730% | -11.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00114 | 151.2% | 0.1718% | 11.0% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00273 | 61.9% | 0.1686% | 10.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.01 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **954**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
