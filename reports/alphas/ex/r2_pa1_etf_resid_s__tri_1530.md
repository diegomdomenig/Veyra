# r2_pa1_etf_resid_s__tri_1530

__tri with the window moved to end at 15:30 of t (partial-day residual as the newest day).

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.08** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.81 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.16 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.35 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.11 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 1.05% |
| daily turnover | 10.5% |
| cost-model cost a year | 3.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.40% / 1.22% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 0.87 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.78 | 0.65 |
| residual Sharpe after momentum and reversal | 0.81 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 1.16 | 0.94 |
| rank IC x 100 | 0.29 | 0.32 |
| IC t-stat | 2.35 | 2.38 |
| P&L t-stat, gross, unsmoothed | 2.11 | 1.94 |
| Sharpe, gross, best-net half-life | 1.08 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.39 |
| best-net half-life | 5 | 10 |
| style R² | 0.49 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.08 | **0.81** | -0.03 | 0.42 | 0.43 |
| unsmoothed (h0) | 0.78 | 0.31 | 0.02 | 0.57 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.32 | 0.03 | -0.11 | 0.07 | 0.21 | -0.04 | -0.63 | 0.11 | -0.18 | 0.01 | 0.17 | 0.09 | 0.02 | 0.05 | 0.49 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.21 | 0.78 | -3.52% | 5.52% | 43.8% |
| 2 | 0.21 | 1.01 | 0.57% | 1.98% | 15.7% |
| 5 | 0.43 | 1.08 | 1.05% | 1.33% | 10.5% |
| 10 | 0.43 | 1.01 | 0.96% | 1.07% | 8.5% |
| 20 | 0.32 | 0.83 | 0.71% | 0.90% | 7.2% |
| 40 | 0.15 | 0.57 | 0.35% | 0.78% | 6.2% |
| 60 | 0.05 | 0.43 | 0.13% | 0.73% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.22 | 0.23 | 0.25 | 0.19 | 0.19 | 0.21 | 0.20 | 0.14 | 0.13 | 0.13 | 0.14 | 0.14 | 0.12 | 0.09 | 0.10 | 0.12 | 0.09 | 0.04 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 1.60 | 0.42 | 0.20 | -4.30 | 1.60 | 0.42 |
| 2013 | 0.06 | -1.08 | -2.45 | -1.04 | -6.21 | -1.08 | -2.45 |
| 2014 | 0.56 | -0.29 | -1.22 | 0.21 | -3.09 | -0.29 | -1.22 |
| 2015 | 0.11 | 0.37 | -0.55 | 0.66 | -2.80 | 0.37 | -0.55 |
| 2016 | 0.58 | 1.74 | 0.82 | 1.68 | -1.44 | 1.74 | 0.82 |
| 2017 | 0.35 | 0.85 | -0.33 | 0.76 | -3.69 | 0.85 | -0.33 |
| 2018 | 0.25 | 1.14 | 0.03 | 1.87 | -1.97 | 1.14 | 0.03 |
| 2019 | -0.12 | 1.06 | 0.08 | -0.71 | -4.06 | 1.06 | 0.08 |
| 2020 | 0.72 | 2.08 | 1.78 | 1.73 | 0.84 | 2.08 | 1.78 |
| 2021 | 0.44 | 2.21 | 1.58 | 1.07 | -0.75 | 2.21 | 1.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.08

- Top 1% of name-days: 53% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 2.73% against 2.62%).
- Against the market: long side 1.40% a year (Sharpe 1.10), short side 1.22% (Sharpe 0.94; positive = its names lagged the market); long share 54%. Raw: long 9.25%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.90% | 0.94 | 0.33 |
| mid | 39% | 1.02% | 1.01 | 0.34 |
| high | 27% | 0.71% | 0.57 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.045% | -1.7% | 2014 |
| PTCT@2013-06-20 | PTCT | 0.041% | 1.6% | 1826 |
| WLL@2004-01-02 | WLL | -0.034% | -1.3% | 2098 |
| MRTX@2013-07-15 | MRTX | -0.031% | -1.2% | 1091 |
| TGI@2004-01-02 | TGI | 0.029% | 1.1% | 2517 |
| PETD@2004-01-02 | PDCE | 0.027% | 1.0% | 2517 |
| INSM@2004-01-02 | INSM | 0.027% | 1.0% | 2055 |
| GKOS@2015-06-25 | GKOS | 0.025% | 0.9% | 1342 |
| FOSL@2004-01-02 | FOSL | -0.024% | -0.9% | 2053 |
| INGN@2014-02-14 | INGN | -0.024% | -0.9% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00110 | 281.1% | -0.3091% | -1.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00094 | 229.0% | -0.2150% | -0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00123 | 170.8% | 0.2097% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00105 | 193.5% | -0.2037% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00055 | 295.4% | 0.1618% | 0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00079 | 199.7% | -0.1576% | -0.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00136 | 110.5% | 0.1499% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00087 | 171.6% | 0.1487% | 0.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00157 | 85.8% | -0.1349% | -0.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00142 | -92.8% | -0.1321% | -0.5% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.78

- Top 1% of name-days: 36% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 2.39% against 2.26%).
- Against the market: long side 1.25% a year (Sharpe 0.83), short side 1.01% (Sharpe 0.68; positive = its names lagged the market); long share 55%. Raw: long 9.11%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 1.20% | 1.06 | 0.33 |
| mid | 30% | 0.67% | 0.55 | 0.33 |
| high | 17% | 0.38% | 0.31 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.035% | -1.5% | 2008 |
| WLL@2004-01-02 | WLL | -0.030% | -1.3% | 2098 |
| IDIX@2004-07-22 | IDIX | -0.030% | -1.3% | 268 |
| CWEI@2004-01-02 |  | -0.029% | -1.3% | 1336 |
| GDOT@2010-07-22 | GDOT | 0.028% | 1.2% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.028% | 1.2% | 2517 |
| OAS@2010-06-17 | OAS | -0.027% | -1.2% | 1907 |
| TMSTw@2014-06-19 | TMST | 0.026% | 1.1% | 1174 |
| TK@2004-01-02 | TK | -0.025% | -1.1% | 1742 |
| INSM@2004-01-02 | INSM | 0.024% | 1.1% | 2049 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00089 | 281.1% | -0.2504% | -1.1% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00100 | 229.0% | -0.2299% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00104 | 170.8% | 0.1779% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00084 | 193.5% | -0.1617% | -0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00079 | 168.1% | -0.1334% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00102 | 130.4% | 0.1334% | 0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00044 | 295.4% | 0.1303% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1228% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00061 | 199.7% | -0.1219% | -0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00103 | 110.5% | 0.1133% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.09 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **1,472**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
