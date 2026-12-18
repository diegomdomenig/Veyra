# r2_pm7_tug_resid_z__sizecond_sum

__sizecond on unscaled leg sums.

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.83 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.83 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 14% / 12% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.38 |
| IC t-stat (Newey-West, 10 lags) | 4.47 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 4.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.59 |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | 0.31 |
| annual return, net of 5 bps | 1.34% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 1.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.31 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.71 | 0.12 |
| residual Sharpe after momentum and reversal | 0.83 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.35 |
| rank IC x 100 | 0.48 | 0.56 |
| IC t-stat | 4.47 | 3.59 |
| P&L t-stat, gross, unsmoothed | 2.19 | 0.37 |
| Sharpe, gross, best-net half-life | 0.83 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.83 | **0.83** | 0.36 | -0.01 | 0.53 |
| unsmoothed (h0) | 0.71 | 0.68 | 0.40 | -0.01 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.09 | -0.02 | 0.02 | -0.03 | -0.18 | 0.70 | 0.03 | 0.30 | 0.16 | -0.26 | -0.28 | -0.12 | -0.20 | 0.14 | 0.58 | 0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.71 | 0.37% | 1.04% | 8.2% |
| 2 | 0.37 | 0.71 | 0.86% | 0.54% | 4.3% |
| 5 | 0.43 | 0.72 | 1.01% | 0.42% | 3.3% |
| 10 | 0.47 | 0.74 | 1.10% | 0.36% | 2.9% |
| 20 | 0.52 | 0.77 | 1.19% | 0.32% | 2.6% |
| 40 | 0.56 | 0.80 | 1.29% | 0.30% | 2.4% |
| 60 | 0.59 | 0.83 | 1.34% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.47 | 0.49 | 0.48 | 0.49 | 0.49 | 0.50 | 0.51 | 0.50 | 0.51 | 0.52 | 0.51 | 0.50 | 0.50 | 0.50 | 0.51 | 0.51 | 0.52 | 0.52 | 0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 2.06 | 1.79 | 1.45 | 0.84 | 2.06 | 1.79 |
| 2013 | 0.40 | 1.84 | 1.51 | 1.57 | 0.77 | 1.84 | 1.51 |
| 2014 | 0.39 | 1.19 | 0.86 | 1.45 | 0.62 | 1.19 | 0.86 |
| 2015 | 0.99 | 1.21 | 0.96 | 1.48 | 0.91 | 1.21 | 0.96 |
| 2016 | 0.15 | 1.12 | 0.85 | 1.63 | 0.95 | 1.12 | 0.85 |
| 2017 | 0.30 | 0.92 | 0.64 | 1.17 | 0.51 | 0.92 | 0.64 |
| 2018 | 1.26 | 2.08 | 1.83 | 1.95 | 1.39 | 2.08 | 1.83 |
| 2019 | 0.27 | -0.48 | -0.68 | -0.25 | -0.76 | -0.48 | -0.68 |
| 2020 | 0.26 | -0.02 | -0.22 | -0.91 | -1.28 | -0.02 | -0.22 |
| 2021 | 0.26 | 0.21 | 0.01 | 0.08 | -0.43 | 0.21 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.83

- Top 1% of name-days: 12% of the gross P&L (14% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.85% against 1.88%).
- Against the market: long side 0.63% a year (Sharpe 0.43), short side 1.25% (Sharpe 0.88; positive = its names lagged the market); long share 34%. Raw: long 8.49%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 1.17% | 0.97 | 0.44 |
| mid | 28% | 0.53% | 0.52 | 0.33 |
| high | 9% | 0.17% | 0.16 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGH@2007-10-10 | TGH | 0.045% | 2.4% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.042% | 2.3% | 903 |
| MRNA@2018-12-07 | MRNA | -0.039% | -2.1% | 525 |
| CYTK@2004-04-29 | CYTK | 0.037% | 2.0% | 1155 |
| TDOC@2015-07-01 | TDOC | 0.037% | 1.9% | 1342 |
| IMMU@2004-01-02 |  | 0.036% | 1.9% | 926 |
| NVAX@2004-01-02 | NVAX | -0.036% | -1.9% | 985 |
| UNFI@2004-01-02 | UNFI | 0.033% | 1.8% | 2517 |
| LPSN@2004-01-02 | LPSN | 0.033% | 1.7% | 2517 |
| CGNX@2004-01-02 | CGNX | 0.032% | 1.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00176 | 171.6% | -0.3019% | -1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00178 | 146.0% | -0.2605% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00086 | 230.9% | -0.1979% | -1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00070 | 281.1% | 0.1964% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00114 | 170.8% | -0.1946% | -1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00138 | 140.1% | 0.1934% | 1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00060 | 295.4% | 0.1786% | 1.0% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00229 | 74.3% | -0.1703% | -0.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00155 | 103.9% | -0.1608% | -0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00093 | 168.1% | -0.1563% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.71

- Top 1% of name-days: -1% of the gross P&L (13% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.58% against 1.66%).
- Against the market: long side 0.61% a year (Sharpe 0.44), short side 1.03% (Sharpe 0.70; positive = its names lagged the market); long share 37%. Raw: long 8.48%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.85% | 0.72 | 0.43 |
| mid | 36% | 0.60% | 0.58 | 0.33 |
| high | 13% | 0.22% | 0.19 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDIT@2016-02-03 | EDIT | -0.042% | -2.5% | 1219 |
| CONN@2004-01-02 | CONN | 0.042% | 2.5% | 1970 |
| TGH@2007-10-10 | TGH | 0.038% | 2.3% | 2517 |
| UNFI@2004-01-02 | UNFI | 0.037% | 2.2% | 2517 |
| BE@2018-07-25 | BE | 0.037% | 2.2% | 547 |
| CVNA@2017-04-28 | CVNA | 0.037% | 2.2% | 903 |
| ENPH@2012-03-30 | ENPH | 0.036% | 2.2% | 989 |
| CYTK@2004-04-29 | CYTK | 0.035% | 2.1% | 1155 |
| PETD@2004-01-02 | PDCE | 0.032% | 1.9% | 2517 |
| EDMC@2009-10-02 | EDMC | 0.031% | 1.9% | 147 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00162 | 171.6% | -0.2779% | -1.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00164 | 146.0% | -0.2388% | -1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00124 | 151.2% | -0.1880% | -1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00150 | 120.1% | 0.1796% | 1.1% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00234 | 74.3% | -0.1737% | -1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00058 | 281.1% | 0.1638% | 1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00100 | 140.1% | 0.1408% | 0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00126 | 110.5% | 0.1390% | 0.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00162 | 85.3% | 0.1384% | 0.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00132 | 103.9% | -0.1368% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.47 | 0.76 |

## Trials

Trials in this window, every evaluation counted: **19,392**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
