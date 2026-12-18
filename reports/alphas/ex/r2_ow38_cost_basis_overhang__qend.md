# r2_ow38_cost_basis_overhang__qend

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; gain at each filer's quarter-end close (no later price).

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.72 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.87 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -58% / 15% / -8% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 1.38 |
| IC t-stat (Newey-West, 10 lags) | 4.27 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 4.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 1.28% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 1.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.63 | 0.27 |
| residual Sharpe after momentum and reversal | 0.72 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.49 |
| rank IC x 100 | 0.47 | 0.74 |
| IC t-stat | 4.27 | 4.91 |
| P&L t-stat, gross, unsmoothed | 1.82 | 0.75 |
| Sharpe, gross, best-net half-life | 0.80 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.80 | **0.72** | 0.10 | 0.01 | 0.04 |
| unsmoothed (h0) | 0.63 | 0.47 | 0.14 | 0.07 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.07 | -0.10 | 0.07 | 0.03 | -0.24 | 0.18 | -0.03 | 0.68 | 0.02 | -0.28 | -0.26 | -0.05 | -0.22 | 0.21 | 0.63 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.63 | 0.18% | 1.16% | 9.2% |
| 2 | 0.26 | 0.61 | 0.67% | 0.63% | 5.0% |
| 5 | 0.30 | 0.60 | 0.76% | 0.49% | 3.9% |
| 10 | 0.34 | 0.61 | 0.84% | 0.42% | 3.3% |
| 20 | 0.40 | 0.66 | 0.98% | 0.37% | 2.9% |
| 40 | 0.50 | 0.75 | 1.19% | 0.33% | 2.6% |
| 60 | 0.55 | 0.80 | 1.28% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.47 | 0.46 | 0.46 | 0.47 | 0.49 | 0.49 | 0.48 | 0.47 | 0.47 | 0.48 | 0.48 | 0.47 | 0.48 | 0.48 | 0.49 | 0.48 | 0.48 | 0.50 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.62 | 0.27 | 0.01 | -0.88 | 0.62 | 0.27 |
| 2013 | 0.28 | -0.24 | -0.59 | 0.16 | -0.65 | -0.24 | -0.59 |
| 2014 | 0.11 | 1.52 | 1.22 | 0.96 | 0.18 | 1.52 | 1.22 |
| 2015 | 0.55 | 3.10 | 2.77 | 2.45 | 1.69 | 3.10 | 2.77 |
| 2016 | -0.04 | -0.11 | -0.31 | -0.63 | -1.07 | -0.11 | -0.31 |
| 2017 | 0.66 | 2.04 | 1.77 | 1.78 | 1.13 | 2.04 | 1.77 |
| 2018 | 0.47 | 0.17 | -0.10 | 0.42 | -0.19 | 0.17 | -0.10 |
| 2019 | 0.92 | 0.86 | 0.56 | 0.50 | -0.20 | 0.86 | 0.56 |
| 2020 | 0.67 | 1.24 | 0.98 | 1.46 | 0.91 | 1.24 | 0.98 |
| 2021 | 0.93 | 0.17 | 0.02 | 0.23 | -0.06 | 0.17 | 0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.80

- Top 1% of name-days: -58% of the gross P&L (15% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.94% against 1.84%).
- Against the market: long side 0.72% a year (Sharpe 0.55), short side 1.09% (Sharpe 0.59; positive = its names lagged the market); long share 40%. Raw: long 8.60%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.84% | 0.77 | 0.36 |
| mid | 50% | 0.92% | 0.80 | 0.34 |
| high | 4% | 0.08% | 0.07 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.078% | 4.2% | 565 |
| ICPT@2012-10-11 | ICPT | 0.077% | 4.2% | 2014 |
| NVAX@2004-01-02 | NVAX | -0.075% | -4.1% | 985 |
| AVII@2004-01-02 | SRPT | -0.053% | -2.9% | 2328 |
| AXSM@2015-11-19 | AXSM | -0.051% | -2.8% | 695 |
| ITMN@2004-01-02 |  | -0.050% | -2.7% | 691 |
| TGTX@2013-05-30 | TGTX | -0.041% | -2.2% | 1579 |
| BCEI@2011-12-15 |  | -0.040% | -2.2% | 1578 |
| TUSK@2016-10-14 | TUSK | -0.040% | -2.2% | 294 |
| PBYI@2012-10-19 | PBYI | 0.040% | 2.2% | 1951 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00216 | 281.1% | 0.6075% | 3.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00214 | 199.7% | -0.4267% | -2.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00231 | 140.1% | -0.3231% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00186 | 145.0% | -0.2689% | -1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00153 | 170.8% | -0.2621% | -1.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00369 | 68.6% | -0.2529% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00130 | 193.5% | -0.2516% | -1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00160 | 151.2% | 0.2413% | 1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00176 | 112.2% | 0.1972% | 1.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00181 | 108.0% | 0.1951% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.63

- Top 1% of name-days: -89% of the gross P&L (16% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.75% against 1.59%).
- Against the market: long side 0.69% a year (Sharpe 0.43), short side 0.87% (Sharpe 0.42; positive = its names lagged the market); long share 44%. Raw: long 8.57%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.83% | 0.71 | 0.36 |
| mid | 60% | 0.96% | 0.76 | 0.34 |
| high | -13% | -0.20% | -0.16 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.092% | 5.8% | 2012 |
| STRP@2013-08-01 |  | 0.067% | 4.2% | 565 |
| NVAX@2004-01-02 | NVAX | -0.064% | -4.1% | 985 |
| ATRA@2014-10-16 | ATRA | -0.049% | -3.1% | 1562 |
| WFR@2004-01-02 | SUNE | -0.047% | -3.0% | 671 |
| LL@2007-11-09 | LL | -0.044% | -2.8% | 2075 |
| FOSL@2004-01-02 | FOSL | 0.044% | 2.8% | 2053 |
| PBYI@2012-10-19 | PBYI | 0.041% | 2.6% | 1951 |
| MAXR@2017-10-10 | MAXR | -0.040% | -2.5% | 748 |
| OVAS@2013-04-30 | OVAS | 0.039% | 2.5% | 463 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00167 | 281.1% | 0.4682% | 3.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00149 | 295.4% | 0.4414% | 2.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00199 | 193.5% | -0.3843% | -2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00184 | 199.7% | -0.3672% | -2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00200 | 151.2% | 0.3031% | 1.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00170 | 170.8% | -0.2898% | -1.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00202 | 140.1% | -0.2837% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00182 | 145.0% | -0.2631% | -1.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00212 | 109.7% | -0.2321% | -1.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00195 | 112.2% | 0.2190% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.42 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **34,050**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
