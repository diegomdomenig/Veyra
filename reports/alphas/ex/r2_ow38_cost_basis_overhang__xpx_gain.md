# r2_ow38_cost_basis_overhang__xpx_gain

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; __xpx, gain side only.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.93 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.98 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 87% / 14% / 14% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 4.20 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 44% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.33 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.62 |
| Sharpe, net, traded one session later | 0.63 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 1.05% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.56% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.61 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.85 | 0.53 |
| residual Sharpe after momentum and reversal | 0.93 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.61 |
| rank IC x 100 | 0.35 | 0.44 |
| IC t-stat | 4.20 | 4.45 |
| P&L t-stat, gross, unsmoothed | 2.33 | 1.55 |
| Sharpe, gross, best-net half-life | 0.96 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 | 0.35 |
| best-net half-life | 20 | 20 |
| style R² | 0.46 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.96 | **0.93** | -0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.85 | 0.66 | 0.01 | 0.13 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | 0.08 | 0.08 | -0.03 | -0.03 | 0.01 | -0.03 | 0.58 | -0.11 | -0.26 | -0.24 | -0.13 | -0.23 | 0.19 | 0.46 | 0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.85 | -0.03% | 1.39% | 11.0% |
| 2 | 0.40 | 0.90 | 0.73% | 0.65% | 5.2% |
| 5 | 0.50 | 0.91 | 0.89% | 0.47% | 3.7% |
| 10 | 0.58 | 0.94 | 1.01% | 0.38% | 3.0% |
| 20 | 0.62 | 0.96 | 1.05% | 0.32% | 2.6% |
| 40 | 0.60 | 0.92 | 0.99% | 0.29% | 2.3% |
| 60 | 0.58 | 0.91 | 0.95% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.36 | 0.37 | 0.36 | 0.36 | 0.36 | 0.35 | 0.35 | 0.35 | 0.33 | 0.35 | 0.36 | 0.37 | 0.39 | 0.39 | 0.40 | 0.39 | 0.39 | 0.42 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | -0.28 | -0.72 | -0.36 | -1.53 | -0.28 | -0.72 |
| 2013 | 0.13 | 0.29 | -0.22 | 0.36 | -0.92 | 0.29 | -0.22 |
| 2014 | 0.43 | 2.06 | 1.65 | 1.76 | 0.58 | 2.06 | 1.65 |
| 2015 | 0.17 | 1.69 | 1.24 | 0.76 | -0.49 | 1.69 | 1.24 |
| 2016 | -0.27 | -0.18 | -0.51 | -0.43 | -1.35 | -0.18 | -0.51 |
| 2017 | 0.34 | 2.21 | 1.81 | 2.04 | 0.87 | 2.21 | 1.81 |
| 2018 | 0.18 | 0.02 | -0.34 | -0.04 | -1.08 | 0.02 | -0.34 |
| 2019 | 0.60 | 0.56 | 0.13 | -0.29 | -1.43 | 0.56 | 0.13 |
| 2020 | 0.62 | 3.00 | 2.69 | 3.62 | 2.94 | 3.00 | 2.69 |
| 2021 | 1.10 | 0.47 | 0.27 | 0.19 | -0.37 | 0.47 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.96

- Top 1% of name-days: 87% of the gross P&L (14% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 1.62% against 1.63%).
- Against the market: long side 1.06% a year (Sharpe 0.66), short side 0.56% (Sharpe 0.62; positive = its names lagged the market); long share 65%. Raw: long 8.94%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.20% | 0.22 | 0.31 |
| mid | 64% | 1.05% | 1.14 | 0.34 |
| high | 24% | 0.38% | 0.41 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.061% | 3.8% | 2517 |
| CWEI@2004-01-02 |  | 0.057% | 3.5% | 1340 |
| STRP@2013-08-01 |  | 0.053% | 3.2% | 565 |
| ICPT@2012-10-11 | ICPT | 0.053% | 3.2% | 2014 |
| PBYI@2012-10-19 | PBYI | 0.049% | 3.0% | 1951 |
| GEVA@2011-11-04 |  | 0.046% | 2.8% | 664 |
| TUSK@2016-10-14 | TUSK | -0.046% | -2.8% | 294 |
| AMRS@2010-09-28 | AMRS | -0.041% | -2.5% | 296 |
| IDXX@2004-01-02 | IDXX | 0.040% | 2.4% | 2517 |
| SDRL@2010-04-15 | SDRL | -0.038% | -2.4% | 1151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00233 | 199.7% | 0.4657% | 2.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00134 | 281.1% | 0.3764% | 2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00200 | 151.2% | 0.3030% | 1.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00199 | 121.7% | 0.2422% | 1.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00204 | 112.2% | 0.2286% | 1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00075 | 295.4% | 0.2224% | 1.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00203 | 108.0% | 0.2194% | 1.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00232 | -89.9% | -0.2083% | -1.3% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00174 | 99.8% | 0.1734% | 1.1% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00204 | -84.5% | -0.1721% | -1.1% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.85

- Top 1% of name-days: 96% of the gross P&L (14% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.55% against 1.60%).
- Against the market: long side 1.22% a year (Sharpe 0.64), short side 0.38% (Sharpe 0.37; positive = its names lagged the market); long share 76%. Raw: long 9.11%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.31% | 0.31 | 0.31 |
| mid | 62% | 1.00% | 1.01 | 0.34 |
| high | 18% | 0.30% | 0.30 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.064% | 4.0% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.064% | 4.0% | 2011 |
| PBYI@2012-10-19 | PBYI | 0.063% | 3.9% | 1951 |
| CWEI@2004-01-02 |  | 0.063% | 3.9% | 1337 |
| STRP@2013-08-01 |  | 0.056% | 3.5% | 565 |
| SGMS@2004-01-02 | SGMS | -0.052% | -3.2% | 2517 |
| SAGE@2014-07-18 | SAGE | 0.049% | 3.1% | 1622 |
| TUSK@2016-10-14 | TUSK | -0.045% | -2.8% | 294 |
| IDXX@2004-01-02 | IDXX | 0.039% | 2.4% | 2517 |
| TLRY@2018-07-19 | TLRY | 0.039% | 2.4% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00216 | 199.7% | 0.4315% | 2.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00130 | 295.4% | 0.3831% | 2.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00235 | 151.2% | 0.3549% | 2.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00223 | 146.0% | 0.3259% | 2.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00109 | 281.1% | 0.3067% | 1.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00208 | 121.7% | 0.2529% | 1.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00193 | 112.2% | 0.2166% | 1.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00233 | -89.9% | -0.2097% | -1.3% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00185 | 108.0% | 0.1999% | 1.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00198 | 99.8% | 0.1975% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.33 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **35,716**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
