# r2_ow38_cost_basis_overhang__xpx_io

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; z(IO x CGO), resid as __xpx.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.04** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.90 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.11 / 1.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -54% / 17% / 3% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 3.80 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.63 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.67 |
| Sharpe, net, traded one session later | 0.66 |
| Sharpe, net of the cost model ($100M) | 0.30 |
| annual return, net of 5 bps | 1.47% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / 0.77% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 0.69 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.04 | 0.69 |
| residual Sharpe after momentum and reversal | 0.90 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 0.76 |
| rank IC x 100 | 0.35 | 0.48 |
| IC t-stat | 3.80 | 4.39 |
| P&L t-stat, gross, unsmoothed | 2.63 | 1.78 |
| Sharpe, gross, best-net half-life | 0.97 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 | 0.41 |
| best-net half-life | 10 | 10 |
| style R² | 0.53 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.04 | **0.90** | 0.16 | 0.05 | 0.12 |
| unsmoothed (h0) | 1.04 | 0.87 | 0.17 | 0.07 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.13 | 0.01 | 0.13 | -0.08 | -0.13 | 0.32 | -0.08 | 0.64 | 0.04 | -0.31 | -0.30 | -0.14 | -0.29 | 0.27 | 0.53 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.42 | 1.04 | 0.95% | 1.13% | 8.9% |
| 2 | 0.67 | 1.04 | 1.48% | 0.57% | 4.5% |
| 5 | 0.68 | 0.99 | 1.48% | 0.43% | 3.4% |
| 10 | 0.68 | 0.97 | 1.47% | 0.37% | 2.9% |
| 20 | 0.66 | 0.93 | 1.41% | 0.33% | 2.6% |
| 40 | 0.64 | 0.90 | 1.33% | 0.31% | 2.5% |
| 60 | 0.61 | 0.88 | 1.27% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.37 | 0.38 | 0.37 | 0.36 | 0.36 | 0.35 | 0.34 | 0.35 | 0.34 | 0.34 | 0.33 | 0.34 | 0.34 | 0.34 | 0.34 | 0.33 | 0.34 | 0.36 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | -0.15 | -0.68 | -0.20 | -1.09 | -0.17 | -0.58 |
| 2013 | 0.13 | 0.74 | 0.26 | 0.72 | -0.06 | 0.86 | 0.48 |
| 2014 | 0.23 | 2.72 | 2.19 | 2.46 | 1.60 | 2.62 | 2.21 |
| 2015 | -0.21 | 1.95 | 1.45 | 1.89 | 1.05 | 2.03 | 1.67 |
| 2016 | 0.01 | 0.47 | 0.12 | 0.42 | -0.18 | 0.22 | -0.04 |
| 2017 | 0.45 | 1.84 | 1.43 | 1.65 | 0.97 | 1.82 | 1.51 |
| 2018 | 0.26 | 0.81 | 0.37 | 0.69 | -0.03 | 1.04 | 0.71 |
| 2019 | 0.92 | 1.22 | 0.78 | 1.22 | 0.50 | 0.92 | 0.58 |
| 2020 | 1.05 | 2.58 | 2.25 | 3.03 | 2.52 | 2.13 | 1.85 |
| 2021 | 0.47 | -0.37 | -0.60 | -0.53 | -0.93 | -0.19 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.04

- Top 1% of name-days: -54% of the gross P&L (17% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 2.35% against 2.29%).
- Against the market: long side 1.53% a year (Sharpe 0.75), short side 0.77% (Sharpe 0.35; positive = its names lagged the market); long share 67%. Raw: long 9.41%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.54% | 0.39 | 0.35 |
| mid | 57% | 1.30% | 0.89 | 0.35 |
| high | 20% | 0.45% | 0.43 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | -0.071% | -3.1% | 695 |
| MGNX@2013-10-10 | MGNX | -0.061% | -2.7% | 1742 |
| ATRA@2014-10-16 | ATRA | -0.061% | -2.7% | 1562 |
| CWEI@2004-01-02 |  | 0.056% | 2.4% | 1340 |
| GEVA@2011-11-04 |  | 0.053% | 2.3% | 663 |
| ENDP@2004-01-02 | ENDP | 0.053% | 2.3% | 1948 |
| SIG@2004-11-16 | SIG | 0.051% | 2.2% | 2517 |
| MELI@2007-08-10 | MELI | 0.051% | 2.2% | 2517 |
| MAXR@2017-10-10 | MAXR | -0.051% | -2.2% | 651 |
| CLVS@2011-11-16 | CLVS | 0.048% | 2.1% | 1913 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00172 | 230.9% | -0.3962% | -1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00218 | 145.0% | -0.3157% | -1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00213 | 146.0% | 0.3104% | 1.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00231 | 112.2% | 0.2593% | 1.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00213 | 108.3% | 0.2302% | 1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00199 | 108.0% | 0.2154% | 0.9% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00248 | 83.9% | -0.2081% | -0.9% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00240 | 83.4% | 0.2000% | 0.9% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00235 | 84.4% | -0.1983% | -0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00108 | 170.8% | -0.1849% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.04

- Top 1% of name-days: -54% of the gross P&L (17% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 2.35% against 2.33%).
- Against the market: long side 1.59% a year (Sharpe 0.74), short side 0.74% (Sharpe 0.33; positive = its names lagged the market); long share 68%. Raw: long 9.47%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.61% | 0.44 | 0.35 |
| mid | 56% | 1.29% | 0.87 | 0.35 |
| high | 18% | 0.43% | 0.40 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | -0.072% | -3.1% | 695 |
| ATRA@2014-10-16 | ATRA | -0.057% | -2.4% | 1562 |
| ENDP@2004-01-02 | ENDP | 0.053% | 2.3% | 1948 |
| CDIS@2004-01-02 | HLX | -0.053% | -2.3% | 1968 |
| SIG@2004-11-16 | SIG | 0.053% | 2.3% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.053% | -2.3% | 1742 |
| MAXR@2017-10-10 | MAXR | -0.052% | -2.2% | 651 |
| CWEI@2004-01-02 |  | 0.052% | 2.2% | 1337 |
| GEVA@2011-11-04 |  | 0.052% | 2.2% | 659 |
| MELI@2007-08-10 | MELI | 0.051% | 2.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00155 | 230.9% | -0.3571% | -1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00228 | 146.0% | 0.3329% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00214 | 145.0% | -0.3097% | -1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00226 | 112.2% | 0.2532% | 1.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00204 | 108.3% | 0.2213% | 1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00190 | 108.0% | 0.2053% | 0.9% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00241 | 83.4% | 0.2011% | 0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00100 | 199.7% | -0.1997% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00141 | 140.1% | 0.1977% | 0.9% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00234 | 84.4% | -0.1977% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.42 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **35,814**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
