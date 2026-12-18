# r2_pm33_hi52_recency__rel

Recency of the 252-session high of the industry-relative cumulative return, as of t-6.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.06 / -0.46 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.34 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -107% / 12% / 24% |
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 1.14 |
| IC t-stat (Newey-West, 10 lags) | 3.65 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0058 / 3.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.19% / -0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.03 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.14 | -0.08 |
| residual Sharpe after momentum and reversal | -0.06 | -0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.04 |
| rank IC x 100 | 0.59 | 0.64 |
| IC t-stat | 3.65 | 2.94 |
| P&L t-stat, gross, unsmoothed | 0.47 | -0.27 |
| Sharpe, gross, best-net half-life | 0.33 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.85 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **-0.06** | 0.71 | -0.00 | 0.89 |
| unsmoothed (h0) | 0.14 | -0.46 | 0.67 | -0.08 | 0.90 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.17 | 0.13 | 0.03 | -0.04 | -0.04 | 0.88 | -0.01 | 0.42 | 0.18 | -0.36 | -0.37 | -0.23 | -0.27 | 0.31 | 0.85 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.14 | -0.54% | 0.75% | 6.0% |
| 2 | -0.06 | 0.17 | -0.19% | 0.51% | 4.0% |
| 5 | -0.00 | 0.20 | -0.01% | 0.43% | 3.4% |
| 10 | 0.04 | 0.23 | 0.13% | 0.38% | 3.0% |
| 20 | 0.07 | 0.25 | 0.24% | 0.34% | 2.7% |
| 40 | 0.12 | 0.29 | 0.40% | 0.31% | 2.5% |
| 60 | 0.17 | 0.33 | 0.58% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.60 | 0.59 | 0.60 | 0.62 | 0.63 | 0.63 | 0.63 | 0.63 | 0.63 | 0.63 | 0.64 | 0.65 | 0.65 | 0.65 | 0.66 | 0.68 | 0.68 | 0.68 | 0.69 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.25 | 0.02 | -0.62 | -1.01 | 0.25 | 0.02 |
| 2013 | 0.38 | 0.51 | 0.23 | 0.60 | 0.06 | 0.51 | 0.23 |
| 2014 | 0.37 | -0.02 | -0.30 | 0.09 | -0.44 | -0.02 | -0.30 |
| 2015 | 1.93 | 1.72 | 1.57 | 1.86 | 1.55 | 1.72 | 1.57 |
| 2016 | -0.31 | -1.50 | -1.68 | -1.83 | -2.24 | -1.50 | -1.68 |
| 2017 | 0.68 | 0.86 | 0.66 | 0.52 | 0.13 | 0.86 | 0.66 |
| 2018 | 1.02 | 0.76 | 0.58 | 0.88 | 0.52 | 0.76 | 0.58 |
| 2019 | -0.07 | -0.59 | -0.75 | -0.84 | -1.16 | -0.59 | -0.75 |
| 2020 | 0.63 | 0.28 | 0.17 | -0.20 | -0.37 | 0.28 | 0.17 |
| 2021 | 1.10 | 1.18 | 1.02 | 1.07 | 0.73 | 1.18 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: -107% of the gross P&L (12% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.13% against 1.13%).
- Against the market: long side 1.19% a year (Sharpe 0.66), short side -0.06% (Sharpe -0.03; positive = its names lagged the market); long share 105%. Raw: long 9.06%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.28% | -0.25 | 0.32 |
| mid | 80% | 0.90% | 0.59 | 0.34 |
| high | 44% | 0.50% | 0.31 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.042% | 3.8% | 782 |
| NVAX@2004-01-02 | NVAX | 0.039% | 3.5% | 985 |
| MPWR@2004-11-19 | MPWR | 0.035% | 3.1% | 2517 |
| EHTH@2006-10-13 | EHTH | 0.035% | 3.1% | 1824 |
| FSLR@2006-11-17 | FSLR | -0.034% | -3.0% | 2517 |
| OMI@2004-01-02 | OMI | 0.032% | 2.9% | 2367 |
| NVDA@2004-01-02 | NVDA | 0.032% | 2.8% | 2517 |
| WLT@2004-01-02 | WLT | 0.032% | 2.8% | 670 |
| IMMU@2004-01-02 |  | 0.031% | 2.8% | 719 |
| TTD@2016-09-21 | TTD | 0.030% | 2.7% | 863 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00102 | 193.5% | -0.1982% | -1.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00188 | 98.0% | 0.1842% | 1.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00168 | 108.0% | 0.1817% | 1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00095 | 172.2% | 0.1639% | 1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00102 | 146.0% | -0.1488% | -1.3% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00166 | 83.4% | 0.1382% | 1.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00145 | 85.3% | -0.1235% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00051 | 230.9% | -0.1172% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00078 | 145.0% | 0.1131% | 1.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00116 | 96.0% | -0.1109% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: -317% of the gross P&L (11% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.44% against 0.46%).
- Against the market: long side 0.66% a year (Sharpe 0.36), short side -0.19% (Sharpe -0.11; positive = its names lagged the market); long share 140%. Raw: long 8.53%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -63% | -0.29% | -0.27 | 0.32 |
| mid | 108% | 0.50% | 0.37 | 0.33 |
| high | 55% | 0.26% | 0.17 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | 0.036% | 7.7% | 719 |
| APA@2004-01-02 | APA | -0.029% | -6.3% | 2496 |
| LACO@2004-01-02 | GDEN | 0.028% | 6.1% | 376 |
| PLNT@2015-08-06 | PLNT | 0.028% | 6.0% | 1135 |
| MPWR@2004-11-19 | MPWR | 0.028% | 6.0% | 2517 |
| ARIA@2004-01-02 |  | 0.026% | 5.6% | 1255 |
| OSTK@2004-01-02 | OSTK | 0.026% | 5.6% | 2180 |
| TRGP@2010-12-07 | TRGP | 0.025% | 5.4% | 2330 |
| NTRA@2015-07-02 | NTRA | 0.025% | 5.4% | 631 |
| SCST@2004-01-02 | SAIA | 0.025% | 5.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00117 | 172.2% | 0.2020% | 4.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00166 | 98.0% | 0.1629% | 3.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00099 | 130.0% | -0.1289% | -2.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00087 | 146.0% | -0.1270% | -2.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00100 | 108.3% | 0.1081% | 2.3% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00136 | -75.9% | -0.1033% | -2.2% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00122 | -82.8% | -0.1007% | -2.2% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00090 | 108.0% | 0.0970% | 2.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00100 | 96.0% | -0.0959% | -2.1% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00111 | 85.3% | -0.0946% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.58 | 0.87 |

## Trials

Trials in this window, every evaluation counted: **28,198**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
