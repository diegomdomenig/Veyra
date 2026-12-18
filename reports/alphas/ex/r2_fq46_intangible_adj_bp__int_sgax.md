# r2_fq46_intangible_adj_bp__int_sgax

__int with the implied SG&A where the SG&A tag is missing.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.01** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.06 / 1.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.94 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 1.02 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.71 |
| Sharpe, net, traded one session later | 0.71 |
| Sharpe, net of the cost model ($100M) | 0.44 |
| annual return, net of 5 bps | 1.15% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.62 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.97 | 0.62 |
| residual Sharpe after momentum and reversal | 1.06 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.47 |
| rank IC x 100 | 0.08 | -0.21 |
| IC t-stat | 1.02 | -1.92 |
| P&L t-stat, gross, unsmoothed | 3.11 | 2.02 |
| Sharpe, gross, best-net half-life | 1.01 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.71 | 0.38 |
| best-net half-life | 60 | 0 |
| style R² | 0.34 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.01 | **1.06** | 0.13 | -0.06 | 0.15 |
| unsmoothed (h0) | 0.97 | 1.04 | 0.13 | -0.07 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.14 | 0.24 | 0.00 | 0.01 | 0.05 | 0.30 | 0.14 | 0.24 | -0.00 | -0.27 | -0.37 | -0.40 | -0.39 | 0.21 | 0.34 | 1.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.63 | 0.97 | 1.09% | 0.33% | 2.7% |
| 2 | 0.65 | 0.95 | 1.11% | 0.27% | 2.1% |
| 5 | 0.65 | 0.94 | 1.11% | 0.25% | 2.0% |
| 10 | 0.65 | 0.94 | 1.10% | 0.24% | 1.9% |
| 20 | 0.67 | 0.96 | 1.12% | 0.24% | 1.9% |
| 40 | 0.70 | 0.99 | 1.14% | 0.24% | 1.9% |
| 60 | 0.71 | 1.01 | 1.15% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.08 | 0.07 | 0.07 | 0.07 | 0.07 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.07 | 0.06 | 0.07 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | -0.52 | -0.95 | -0.64 | -1.15 | -0.52 | -0.95 |
| 2013 | -0.30 | 0.88 | 0.41 | 0.58 | 0.03 | 0.88 | 0.41 |
| 2014 | 0.29 | 1.71 | 1.31 | 1.99 | 1.54 | 1.71 | 1.31 |
| 2015 | 0.03 | 1.14 | 0.79 | 1.25 | 0.85 | 1.14 | 0.79 |
| 2016 | -0.13 | -0.33 | -0.65 | -0.30 | -0.67 | -0.33 | -0.65 |
| 2017 | 0.15 | 1.61 | 1.27 | 1.68 | 1.29 | 1.61 | 1.27 |
| 2018 | 1.05 | 3.39 | 3.08 | 3.52 | 3.16 | 3.39 | 3.08 |
| 2019 | -0.47 | -0.96 | -1.29 | -1.20 | -1.58 | -0.96 | -1.29 |
| 2020 | 0.19 | 1.60 | 1.40 | 1.49 | 1.27 | 1.60 | 1.40 |
| 2021 | 0.29 | 1.24 | 0.92 | 1.08 | 0.73 | 1.24 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.01

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 1.50% against 1.64%).
- Against the market: long side 1.37% a year (Sharpe 1.46), short side 0.27% (Sharpe 0.21; positive = its names lagged the market); long share 83%. Raw: long 9.23%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.56% | 0.60 | 0.35 |
| mid | 19% | 0.32% | 0.36 | 0.33 |
| high | 46% | 0.76% | 1.23 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.052% | 3.2% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.052% | -3.2% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.050% | -3.0% | 1471 |
| HCA@2011-03-10 | HCA | 0.038% | 2.3% | 2476 |
| AVII@2004-01-02 | SRPT | 0.036% | 2.2% | 2328 |
| AMHC@2004-01-02 | TVTY | -0.036% | -2.2% | 2517 |
| ABFS@2004-01-02 | ARCB | -0.035% | -2.2% | 2517 |
| MU@2004-01-02 | MU | 0.035% | 2.1% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.034% | 2.0% | 2517 |
| ASF@2004-01-02 | NSP | 0.033% | 2.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00096 | 230.9% | 0.2217% | 1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00080 | 193.5% | 0.1544% | 0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00050 | 295.4% | -0.1477% | -0.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00127 | 114.4% | -0.1450% | -0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00047 | 281.1% | -0.1310% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00075 | 171.6% | 0.1283% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00073 | 170.8% | 0.1255% | 0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00072 | 172.2% | 0.1233% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 130.4% | 0.1179% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00080 | 145.0% | -0.1165% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.97

- Top 1% of name-days: 54% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.48% against 1.67%).
- Against the market: long side 1.52% a year (Sharpe 1.55), short side 0.15% (Sharpe 0.10; positive = its names lagged the market); long share 91%. Raw: long 9.41%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.60% | 0.62 | 0.35 |
| mid | 19% | 0.32% | 0.33 | 0.33 |
| high | 45% | 0.75% | 1.20 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.054% | 3.2% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.051% | -3.1% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.049% | -3.0% | 1471 |
| AVII@2004-01-02 | SRPT | 0.045% | 2.7% | 2327 |
| HCA@2011-03-10 | HCA | 0.038% | 2.3% | 2476 |
| HOME@2016-08-04 |  | 0.035% | 2.1% | 665 |
| ABFS@2004-01-02 | ARCB | -0.033% | -1.9% | 2517 |
| ASF@2004-01-02 | NSP | 0.032% | 1.9% | 2517 |
| MU@2004-01-02 | MU | 0.032% | 1.9% | 2517 |
| OIS@2004-01-02 | OIS | 0.032% | 1.9% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 230.9% | 0.2087% | 1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00081 | 193.5% | 0.1575% | 0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00087 | 171.6% | 0.1489% | 0.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00128 | 114.4% | -0.1459% | -0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00046 | 281.1% | -0.1283% | -0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00070 | 170.8% | 0.1190% | 0.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00135 | -87.3% | 0.1181% | 0.7% | yes |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00136 | 83.0% | -0.1130% | -0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00067 | 168.1% | 0.1129% | 0.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00065 | 172.2% | 0.1127% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.15 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **49,576**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
