# r2_pm10_jump_mom__sign

Count of up minus down jumps (size ignored).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.22** |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.00 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.14 / -0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4% / 14% / 63% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.78 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 41% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.07 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.21 | -0.31 |
| residual Sharpe after momentum and reversal | -0.00 | -0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.02 |
| rank IC x 100 | -0.07 | -0.05 |
| IC t-stat | -0.78 | -0.46 |
| P&L t-stat, gross, unsmoothed | -0.62 | -0.99 |
| Sharpe, gross, best-net half-life | 0.22 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.22 | **-0.00** | 0.37 | -0.05 | 0.59 |
| unsmoothed (h0) | -0.21 | -0.03 | 0.18 | -0.25 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.15 | 0.16 | -0.01 | -0.01 | -0.01 | 0.73 | 0.07 | 0.20 | 0.18 | -0.25 | -0.30 | -0.32 | -0.15 | 0.16 | 0.61 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | -0.21 | -1.72% | 1.01% | 8.0% |
| 2 | -0.70 | -0.23 | -1.47% | 0.73% | 5.8% |
| 5 | -0.64 | -0.22 | -1.32% | 0.62% | 4.9% |
| 10 | -0.52 | -0.13 | -1.06% | 0.54% | 4.3% |
| 20 | -0.35 | 0.00 | -0.71% | 0.47% | 3.7% |
| 40 | -0.15 | 0.16 | -0.31% | 0.41% | 3.2% |
| 60 | -0.06 | 0.22 | -0.14% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.07 | -0.08 | -0.07 | -0.08 | -0.08 | -0.06 | -0.04 | -0.06 | -0.03 | -0.02 | -0.02 | -0.01 | -0.03 | -0.04 | -0.03 | -0.02 | 0.00 | 0.03 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | -0.10 | -0.42 | -0.84 | -1.62 | -0.10 | -0.42 |
| 2013 | 0.23 | 1.61 | 1.23 | 1.36 | 0.45 | 1.61 | 1.23 |
| 2014 | 0.02 | 0.62 | 0.30 | 0.85 | 0.26 | 0.62 | 0.30 |
| 2015 | 0.10 | 0.07 | -0.17 | 0.29 | -0.35 | 0.07 | -0.17 |
| 2016 | -0.38 | -1.85 | -2.20 | -0.79 | -1.55 | -1.85 | -2.20 |
| 2017 | -0.03 | 0.83 | 0.54 | 0.64 | -0.15 | 0.83 | 0.54 |
| 2018 | 0.01 | 0.52 | 0.23 | -0.45 | -1.25 | 0.52 | 0.23 |
| 2019 | -0.51 | -0.57 | -0.87 | -1.11 | -1.86 | -0.57 | -0.87 |
| 2020 | -0.24 | -0.29 | -0.51 | -0.85 | -1.21 | -0.29 | -0.51 |
| 2021 | 0.15 | 1.65 | 1.36 | -0.23 | -0.82 | 1.65 | 1.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.22

- Top 1% of name-days: -4% of the gross P&L (14% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.30% against 0.49%).
- Against the market: long side 0.14% a year (Sharpe 0.10), short side 0.37% (Sharpe 0.32; positive = its names lagged the market); long share 28%. Raw: long 7.96%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.27% | 0.31 | 0.33 |
| mid | 38% | 0.19% | 0.17 | 0.34 |
| high | 7% | 0.03% | 0.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.092% | 18.9% | 2285 |
| PRTA@2012-12-21 | PRTA | 0.054% | 11.2% | 1932 |
| PBYI@2012-10-19 | PBYI | -0.049% | -10.0% | 1972 |
| INHX@2004-06-04 |  | 0.047% | 9.6% | 40 |
| MARA@2014-07-28 | MARA | 0.044% | 9.1% | 251 |
| GTLS@2006-07-26 | GTLS | 0.040% | 8.3% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.039% | 8.1% | 985 |
| MSTR@2004-01-02 | MSTR | 0.039% | 8.0% | 2517 |
| DFNS@2020-03-23 | IRNT | -0.038% | -7.7% | 42 |
| SOLR@2008-07-24 |  | 0.036% | 7.5% | 506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00316 | 140.1% | 0.4422% | 9.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00110 | 295.4% | -0.3243% | -6.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00158 | 199.7% | 0.3161% | 6.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00364 | 85.8% | 0.3124% | 6.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00326 | 86.9% | 0.2834% | 5.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00198 | 103.9% | 0.2059% | 4.2% |  |
| 2020-04-08 | EFC@2010-10-08 | EFC | -0.00265 | 74.7% | -0.1983% | -4.1% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00085 | 229.0% | 0.1941% | 4.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00116 | 151.2% | 0.1761% | 3.6% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00279 | 61.9% | 0.1726% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.21

- Top 1% of name-days: 32% of the gross P&L (14% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe -0.30 (return a year -0.63% against -0.46%).
- Against the market: long side -0.25% a year (Sharpe -0.21), short side -0.22% (Sharpe -0.17; positive = its names lagged the market); long share 53%. Raw: long 7.59%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -50% | 0.23% | 0.24 | 0.33 |
| mid | 37% | -0.17% | -0.17 | 0.34 |
| high | 112% | -0.52% | -0.48 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.069% | -14.9% | 2285 |
| CZR@2004-01-06 | CZR | -0.037% | 8.0% | 2162 |
| SOLR@2008-07-24 |  | 0.035% | -7.7% | 506 |
| PBYI@2012-10-19 | PBYI | -0.034% | 7.4% | 1972 |
| AXSM@2015-11-19 | AXSM | -0.033% | 7.3% | 695 |
| IDIX@2004-07-22 |  | 0.033% | -7.2% | 313 |
| FLGT@2016-09-29 | FLGT | -0.033% | 7.1% | 442 |
| PTCT@2013-06-20 | PTCT | -0.032% | 7.0% | 1826 |
| INHX@2004-06-04 |  | 0.030% | -6.5% | 40 |
| TASR@2004-01-02 | AXON | 0.029% | -6.3% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00154 | 229.0% | 0.3534% | -7.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00202 | 140.1% | 0.2826% | -6.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00261 | 103.9% | 0.2708% | -5.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00072 | 295.4% | -0.2138% | 4.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00218 | -92.8% | 0.2022% | -4.4% | yes |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00230 | 85.8% | 0.1978% | -4.3% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00095 | 188.8% | 0.1791% | -3.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00088 | 199.7% | 0.1749% | -3.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00173 | 86.9% | 0.1504% | -3.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00088 | 170.8% | -0.1501% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.00 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **898**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
