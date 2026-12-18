# r2_pm10_jump_mom__thr4

Higher jump threshold: 4 sigma.

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.25 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.30 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 13% / 15% / 38% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.55 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 56% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.30 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.03 | -0.12 |
| residual Sharpe after momentum and reversal | 0.25 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.24 |
| rank IC x 100 | -0.05 | 0.04 |
| IC t-stat | -0.55 | 0.41 |
| P&L t-stat, gross, unsmoothed | 0.08 | -0.35 |
| Sharpe, gross, best-net half-life | 0.40 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.57 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.25** | 0.37 | -0.04 | 0.54 |
| unsmoothed (h0) | 0.03 | 0.15 | 0.22 | -0.20 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.14 | 0.21 | -0.01 | -0.01 | 0.00 | 0.70 | 0.04 | 0.20 | 0.17 | -0.25 | -0.28 | -0.28 | -0.28 | 0.14 | 0.57 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | 0.03 | -1.13% | 0.94% | 7.4% |
| 2 | -0.45 | -0.00 | -0.95% | 0.70% | 5.5% |
| 5 | -0.38 | 0.03 | -0.78% | 0.60% | 4.8% |
| 10 | -0.24 | 0.13 | -0.51% | 0.54% | 4.3% |
| 20 | -0.09 | 0.25 | -0.20% | 0.47% | 3.7% |
| 40 | 0.06 | 0.36 | 0.14% | 0.41% | 3.2% |
| 60 | 0.12 | 0.40 | 0.28% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.05 | -0.05 | -0.07 | -0.08 | -0.08 | -0.06 | -0.03 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.07 | -0.08 | -0.07 | -0.07 | -0.05 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.77 | 0.50 | 0.31 | -0.26 | 0.77 | 0.50 |
| 2013 | 0.15 | 0.98 | 0.63 | 1.29 | 0.58 | 0.98 | 0.63 |
| 2014 | -0.02 | 0.51 | 0.16 | 0.45 | -0.18 | 0.51 | 0.16 |
| 2015 | 0.21 | 0.43 | 0.19 | 0.72 | 0.17 | 0.43 | 0.19 |
| 2016 | -0.33 | -1.96 | -2.28 | -1.03 | -1.69 | -1.96 | -2.28 |
| 2017 | 0.12 | 0.98 | 0.71 | 1.21 | 0.54 | 0.98 | 0.71 |
| 2018 | 0.14 | 1.01 | 0.74 | 0.64 | -0.01 | 1.01 | 0.74 |
| 2019 | -0.60 | -0.73 | -1.02 | -1.10 | -1.74 | -0.73 | -1.02 |
| 2020 | -0.57 | 0.10 | -0.14 | -1.28 | -1.66 | 0.10 | -0.14 |
| 2021 | 0.48 | 1.70 | 1.44 | 0.67 | 0.15 | 1.70 | 1.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: 13% of the gross P&L (15% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.66% against 0.91%).
- Against the market: long side 0.68% a year (Sharpe 0.44), short side 0.29% (Sharpe 0.22; positive = its names lagged the market); long share 70%. Raw: long 8.50%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.24% | 0.25 | 0.34 |
| mid | 43% | 0.39% | 0.33 | 0.34 |
| high | 32% | 0.29% | 0.24 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.101% | 11.1% | 2285 |
| INHX@2004-06-04 |  | 0.064% | 7.0% | 40 |
| PRTA@2012-12-21 | PRTA | 0.057% | 6.2% | 1911 |
| OMI@2004-01-02 | OMI | 0.054% | 5.9% | 2367 |
| AVII@2004-01-02 | SRPT | 0.049% | 5.3% | 2328 |
| PBYI@2012-10-19 | PBYI | -0.048% | -5.2% | 1951 |
| DFNS@2020-03-23 | IRNT | -0.046% | -5.0% | 42 |
| PLUG@2004-01-02 | PLUG | 0.040% | 4.4% | 442 |
| MOXC@2016-11-15 | MOXC | 0.040% | 4.4% | 85 |
| MSTR@2004-01-02 | MSTR | 0.039% | 4.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00413 | 199.7% | 0.8254% | 9.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00432 | 140.1% | 0.6057% | 6.6% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00459 | 61.9% | 0.2838% | 3.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00093 | 295.4% | -0.2752% | -3.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00221 | 103.9% | 0.2292% | 2.5% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00283 | 76.3% | -0.2157% | -2.4% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00342 | 61.9% | 0.2118% | 2.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00206 | 87.3% | 0.1800% | 2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00131 | 134.8% | 0.1766% | 1.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00177 | 95.9% | 0.1701% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: 75% of the gross P&L (16% of the absolute contributions); top 10 names: -65%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.11% against 0.06%).
- Against the market: long side 0.23% a year (Sharpe 0.16), short side -0.15% (Sharpe -0.10; positive = its names lagged the market); long share 313%. Raw: long 8.08%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 179% | 0.11% | 0.12 | 0.33 |
| mid | 158% | 0.10% | 0.09 | 0.35 |
| high | -236% | -0.14% | -0.13 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.082% | 135.4% | 2285 |
| IRTC@2016-10-20 | IRTC | 0.053% | 86.6% | 1048 |
| CD@2004-01-02 | CAR | -0.052% | -86.4% | 2517 |
| APA@2004-01-02 | APA | -0.048% | -78.9% | 2496 |
| INHX@2004-06-04 |  | 0.044% | 72.4% | 40 |
| PRTA@2012-12-21 | PRTA | 0.043% | 70.5% | 1911 |
| TGI@2004-01-02 | TGI | -0.041% | -68.2% | 2517 |
| RETA@2016-05-26 | RETA | -0.041% | -68.2% | 838 |
| NLNK@2011-11-11 | NLNK | -0.039% | -65.0% | 1049 |
| PTCT@2013-06-20 | PTCT | -0.039% | -63.6% | 1826 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00248 | 199.7% | 0.4948% | 81.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00298 | 140.1% | 0.4178% | 68.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00341 | 103.9% | 0.3544% | 58.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00099 | 295.4% | -0.2912% | -48.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00151 | 170.8% | -0.2586% | -42.6% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.00355 | 52.7% | 0.1870% | 30.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00200 | 87.0% | -0.1737% | -28.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00287 | -60.0% | -0.1722% | -28.4% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00277 | 61.9% | 0.1711% | 28.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00121 | 134.8% | 0.1630% | 26.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.03 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **7,016**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
