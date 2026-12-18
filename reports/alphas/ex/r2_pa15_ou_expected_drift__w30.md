# r2_pa15_ou_expected_drift__w30

PA15 with a 30-session fit (window plateau).

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.63 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.92 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 13% / -3% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.53 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 6.7% |
| cost-model cost a year | 2.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.46% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.84 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.85 | 0.77 |
| residual Sharpe after momentum and reversal | 0.63 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.86 |
| rank IC x 100 | 0.11 | 0.12 |
| IC t-stat | 1.53 | 1.58 |
| P&L t-stat, gross, unsmoothed | 2.10 | 1.94 |
| Sharpe, gross, best-net half-life | 0.73 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.89 | **0.63** | 0.03 | 0.11 | 0.11 |
| unsmoothed (h0) | 0.85 | 0.37 | 0.06 | 0.26 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.16 | 0.07 | -0.03 | -0.01 | 0.16 | 0.07 | -0.16 | 0.12 | -0.17 | 0.02 | -0.01 | -0.05 | -0.05 | -0.01 | 0.09 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.71 | 0.85 | -5.45% | 6.45% | 51.2% |
| 2 | -1.73 | 0.59 | -2.36% | 2.92% | 23.2% |
| 5 | -1.06 | 0.68 | -1.41% | 2.06% | 16.3% |
| 10 | -0.63 | 0.83 | -0.80% | 1.61% | 12.8% |
| 20 | -0.31 | 0.89 | -0.39% | 1.25% | 9.9% |
| 40 | -0.16 | 0.81 | -0.20% | 0.97% | 7.7% |
| 60 | -0.12 | 0.73 | -0.15% | 0.85% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.09 | 0.06 | 0.03 | 0.05 | 0.08 | 0.08 | 0.10 | 0.13 | 0.11 | 0.11 | 0.06 | 0.06 | 0.03 | 0.03 | 0.05 | 0.04 | 0.07 | 0.06 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 1.13 | -0.62 | 2.91 | -4.31 | 0.53 | -0.66 |
| 2013 | -0.09 | 0.17 | -1.44 | 0.77 | -7.27 | -0.23 | -1.24 |
| 2014 | -0.08 | 2.86 | 1.27 | -0.28 | -6.88 | 2.64 | 1.58 |
| 2015 | 0.35 | 0.50 | -0.79 | 1.02 | -5.05 | 0.88 | 0.02 |
| 2016 | 0.07 | 0.99 | -0.48 | 0.08 | -5.90 | 0.36 | -0.65 |
| 2017 | 0.19 | -0.74 | -2.13 | 0.19 | -6.46 | -0.37 | -1.33 |
| 2018 | 0.28 | -0.03 | -1.50 | 1.68 | -4.63 | 0.04 | -1.01 |
| 2019 | -0.35 | 0.32 | -0.91 | -1.12 | -6.50 | 0.18 | -0.71 |
| 2020 | 0.17 | 1.82 | 1.14 | 1.85 | -0.39 | 1.51 | 0.99 |
| 2021 | 0.19 | 1.40 | 0.29 | 1.06 | -2.69 | 1.22 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.89

- Top 1% of name-days: 35% of the gross P&L (13% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 1.12% against 1.11%).
- Against the market: long side 0.59% a year (Sharpe 0.83), short side 0.51% (Sharpe 0.69; positive = its names lagged the market); long share 54%. Raw: long 8.47%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.22% | 0.30 | 0.34 |
| mid | 45% | 0.50% | 0.68 | 0.33 |
| high | 35% | 0.39% | 0.58 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.045% | 4.0% | 813 |
| ESPR@2013-06-26 | ESPR | 0.037% | 3.4% | 1721 |
| VNDA@2006-04-12 | VNDA | -0.035% | -3.2% | 2057 |
| ABFS@2004-01-02 | ARCB | -0.034% | -3.0% | 2517 |
| ACAD@2004-05-27 | ACAD | -0.028% | -2.6% | 2204 |
| MGNX@2013-10-10 | MGNX | 0.025% | 2.3% | 1501 |
| OKE@2004-01-02 | OKE | -0.024% | -2.2% | 2517 |
| AVII@2004-01-02 | SRPT | -0.024% | -2.2% | 2267 |
| VECO@2004-01-02 | VECO | 0.024% | 2.2% | 2517 |
| NPTN@2011-02-02 | NPTN | -0.024% | -2.1% | 1173 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00286 | 95.9% | -0.2743% | -2.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00166 | 130.4% | 0.2165% | 2.0% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00247 | 64.4% | -0.1591% | -1.4% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00246 | -57.8% | 0.1421% | 1.3% |  |
| 2021-02-02 | NABI@2004-01-02 | VXRT | -0.00245 | 49.8% | -0.1223% | -1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00072 | 168.1% | -0.1217% | -1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00092 | 130.0% | 0.1195% | 1.1% |  |
| 2015-11-11 | EROS@2013-11-13 | EROS | -0.00379 | -31.4% | 0.1191% | 1.1% |  |
| 2015-08-17 | ZU@2013-11-15 | ZU | -0.00237 | 49.1% | -0.1165% | -1.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00104 | 109.7% | -0.1142% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.85

- Top 1% of name-days: 33% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.29% against 1.26%).
- Against the market: long side 0.51% a year (Sharpe 0.64), short side 0.75% (Sharpe 0.89; positive = its names lagged the market); long share 41%. Raw: long 8.39%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.51% | 0.66 | 0.33 |
| mid | 31% | 0.39% | 0.49 | 0.33 |
| high | 28% | 0.35% | 0.50 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.035% | -2.8% | 1696 |
| ASPS@2009-08-10 | ASPS | -0.028% | -2.2% | 2025 |
| CARA@2014-01-31 | CARA | -0.026% | -2.1% | 1211 |
| KRA@2009-12-17 | KRA | 0.026% | 2.1% | 2397 |
| RDYN@2006-06-28 | CSII | 0.026% | 2.0% | 1494 |
| KOP@2006-02-01 | KOP | 0.025% | 2.0% | 2421 |
| VNDA@2006-04-12 | VNDA | -0.024% | -1.9% | 1909 |
| SM@2004-01-02 | SM | -0.024% | -1.9% | 2140 |
| MBI@2004-01-02 | MBI | -0.024% | -1.9% | 2381 |
| LCI@2004-01-02 | LCI | 0.023% | 1.9% | 1460 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00105 | 145.0% | 0.1523% | 1.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00104 | 119.6% | -0.1239% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00052 | 230.9% | -0.1189% | -0.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00117 | 99.8% | 0.1170% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00088 | 121.7% | 0.1076% | 0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00099 | 108.0% | -0.1066% | -0.8% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00114 | 92.8% | 0.1061% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00062 | 170.8% | -0.1054% | -0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00094 | 112.2% | -0.1051% | -0.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00095 | 109.7% | -0.1047% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.14 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **28,800**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
