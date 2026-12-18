# r2_pm6_id_mom_term__avg63

Main averaged over its last 63 sessions (slower than h60).

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.44 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.58 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -63% / 13% / 6% |
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 4.63 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 4.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 1.19% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / 0.93% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.49 | 0.09 |
| residual Sharpe after momentum and reversal | 0.44 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.24 |
| rank IC x 100 | 0.67 | 0.81 |
| IC t-stat | 4.63 | 3.86 |
| P&L t-stat, gross, unsmoothed | 1.60 | 0.28 |
| Sharpe, gross, best-net half-life | 0.56 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.44** | 0.57 | 0.00 | 0.70 |
| unsmoothed (h0) | 0.49 | 0.31 | 0.67 | 0.02 | 0.82 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.12 | 0.05 | 0.04 | -0.04 | -0.11 | 0.80 | -0.00 | 0.46 | 0.12 | -0.34 | -0.37 | -0.19 | -0.27 | 0.25 | 0.74 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.31 | 0.49 | 1.04% | 0.35% | 2.8% |
| 2 | 0.32 | 0.49 | 1.05% | 0.32% | 2.6% |
| 5 | 0.32 | 0.49 | 1.05% | 0.31% | 2.5% |
| 10 | 0.32 | 0.49 | 1.04% | 0.30% | 2.4% |
| 20 | 0.33 | 0.50 | 1.04% | 0.29% | 2.3% |
| 40 | 0.36 | 0.53 | 1.11% | 0.28% | 2.3% |
| 60 | 0.39 | 0.56 | 1.19% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.68 | 0.67 | 0.67 | 0.68 | 0.69 | 0.69 | 0.69 | 0.69 | 0.68 | 0.68 | 0.68 | 0.68 | 0.68 | 0.67 | 0.68 | 0.68 | 0.68 | 0.68 | 0.67 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.82 | 1.44 | 1.22 | 1.30 | 1.06 | 1.44 | 1.22 |
| 2013 | 0.51 | 1.60 | 1.34 | 1.35 | 1.06 | 1.60 | 1.34 |
| 2014 | 0.41 | 0.86 | 0.58 | 0.53 | 0.23 | 0.86 | 0.58 |
| 2015 | 1.51 | 1.44 | 1.28 | 1.51 | 1.35 | 1.44 | 1.28 |
| 2016 | 0.05 | -0.54 | -0.71 | -0.24 | -0.47 | -0.54 | -0.71 |
| 2017 | 0.45 | 1.14 | 0.92 | 1.00 | 0.77 | 1.14 | 0.92 |
| 2018 | 1.24 | 1.09 | 0.90 | 1.31 | 1.13 | 1.09 | 0.90 |
| 2019 | 0.30 | -0.45 | -0.60 | -0.46 | -0.62 | -0.45 | -0.60 |
| 2020 | 0.63 | 0.36 | 0.21 | -0.27 | -0.41 | 0.36 | 0.21 |
| 2021 | 0.81 | 0.23 | 0.09 | 0.29 | 0.13 | 0.23 | 0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: -63% of the gross P&L (13% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.76% against 1.72%).
- Against the market: long side 0.79% a year (Sharpe 0.45), short side 0.93% (Sharpe 0.60; positive = its names lagged the market); long share 46%. Raw: long 8.65%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.83% | 0.75 | 0.33 |
| mid | 47% | 0.81% | 0.57 | 0.34 |
| high | 5% | 0.09% | 0.07 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.056% | -3.2% | 525 |
| NVAX@2004-01-02 | NVAX | -0.047% | -2.7% | 985 |
| AMC@2013-12-18 | AMC | -0.045% | -2.6% | 1491 |
| ICPT@2012-10-11 | ICPT | 0.039% | 2.3% | 2014 |
| ENPH@2012-03-30 | ENPH | 0.038% | 2.2% | 989 |
| TGH@2007-10-10 | TGH | 0.038% | 2.2% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.036% | 2.1% | 903 |
| EHTH@2006-10-13 | EHTH | 0.035% | 2.0% | 1824 |
| WLT@2004-01-02 | WLT | 0.034% | 2.0% | 670 |
| ZONA@2004-01-02 | RPRX | 0.033% | 1.9% | 674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00147 | 230.9% | -0.3386% | -2.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00116 | 281.1% | 0.3264% | 1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00191 | 145.0% | 0.2764% | 1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00222 | 95.2% | -0.2117% | -1.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00226 | 85.8% | -0.1941% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00111 | 171.6% | -0.1906% | -1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00109 | 146.0% | -0.1593% | -0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00091 | 170.8% | -0.1550% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00105 | 140.1% | 0.1467% | 0.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00197 | 74.3% | -0.1466% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: -63% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.65% against 1.64%).
- Against the market: long side 0.77% a year (Sharpe 0.43), short side 0.86% (Sharpe 0.51; positive = its names lagged the market); long share 47%. Raw: long 8.64%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.76% | 0.65 | 0.33 |
| mid | 52% | 0.85% | 0.59 | 0.34 |
| high | 2% | 0.04% | 0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.041% | -2.5% | 525 |
| TGH@2007-10-10 | TGH | 0.036% | 2.2% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.034% | -2.0% | 985 |
| ENPH@2012-03-30 | ENPH | 0.033% | 2.0% | 989 |
| OCN@2004-01-02 | OCN | 0.031% | 1.9% | 1125 |
| AMC@2013-12-18 | AMC | -0.030% | -1.8% | 1491 |
| PCYC@2004-01-02 |  | 0.029% | 1.7% | 857 |
| CAND@2004-01-02 | ICON | 0.028% | 1.7% | 1469 |
| ICPT@2012-10-11 | ICPT | 0.028% | 1.7% | 2014 |
| WOR@2004-01-02 | WOR | 0.028% | 1.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00093 | 281.1% | 0.2622% | 1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00164 | 145.0% | 0.2383% | 1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00126 | 171.6% | -0.2156% | -1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00135 | 146.0% | -0.1974% | -1.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00213 | 69.2% | 0.1473% | 0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00154 | 95.2% | -0.1467% | -0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00168 | 85.8% | -0.1440% | -0.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00186 | 74.3% | -0.1383% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00065 | 193.5% | -0.1251% | -0.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00145 | 83.0% | -0.1201% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.67 | 0.75 |

## Trials

Trials in this window, every evaluation counted: **5,574**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
