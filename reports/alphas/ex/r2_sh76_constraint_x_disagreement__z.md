# r2_sh76_constraint_x_disagreement__z

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); the catalogue's product, z transform.

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.03** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.12 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.08 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2711% / 16% / -405% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.47 |
| IC t-stat (Newey-West, 10 lags) | -1.56 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 67% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / -0.26% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | 0.00 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.28 | -0.19 |
| residual Sharpe after momentum and reversal | 0.12 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.11 |
| rank IC x 100 | -0.19 | 0.24 |
| IC t-stat | -1.56 | 2.23 |
| P&L t-stat, gross, unsmoothed | -0.84 | -0.56 |
| Sharpe, gross, best-net half-life | 0.03 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.03 | **0.12** | -0.03 | -0.05 | 0.01 |
| unsmoothed (h0) | -0.28 | -0.27 | -0.03 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.03 | -0.33 | -0.03 | 0.13 | -0.73 | -0.05 | 0.04 | 0.03 | 0.08 | 0.09 | 0.10 | 0.17 | 0.07 | -0.17 | 0.60 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | -0.28 | -2.14% | 1.23% | 9.7% |
| 2 | -0.67 | -0.24 | -1.57% | 0.76% | 6.0% |
| 5 | -0.58 | -0.21 | -1.36% | 0.61% | 4.8% |
| 10 | -0.51 | -0.19 | -1.22% | 0.51% | 4.1% |
| 20 | -0.41 | -0.13 | -1.01% | 0.44% | 3.5% |
| 40 | -0.28 | -0.03 | -0.71% | 0.39% | 3.1% |
| 60 | -0.21 | 0.03 | -0.53% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.18 | -0.17 | -0.19 | -0.19 | -0.18 | -0.18 | -0.17 | -0.15 | -0.15 | -0.16 | -0.17 | -0.18 | -0.18 | -0.18 | -0.19 | -0.20 | -0.20 | -0.20 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.63 | 0.36 | 1.75 | 1.05 | 0.63 | 0.36 |
| 2013 | -0.08 | -0.20 | -0.49 | -0.07 | -0.87 | -0.20 | -0.49 |
| 2014 | -0.54 | 1.63 | 1.37 | 0.99 | 0.23 | 1.63 | 1.37 |
| 2015 | -0.56 | 2.35 | 2.06 | 0.41 | -0.41 | 2.35 | 2.06 |
| 2016 | 0.05 | 0.42 | 0.12 | -0.22 | -1.01 | 0.42 | 0.12 |
| 2017 | -0.15 | -0.29 | -0.59 | -0.19 | -0.88 | -0.29 | -0.59 |
| 2018 | -0.26 | -1.56 | -1.88 | -1.10 | -1.93 | -1.56 | -1.88 |
| 2019 | 0.06 | 0.43 | 0.13 | 0.14 | -0.65 | 0.43 | 0.13 |
| 2020 | -0.44 | -2.42 | -2.61 | -2.52 | -2.95 | -2.42 | -2.61 |
| 2021 | -0.05 | 0.76 | 0.59 | -0.33 | -0.75 | 0.76 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.03

- Top 1% of name-days: -2711% of the gross P&L (16% of the absolute contributions); top 10 names: -405%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.20% against 0.08%).
- Against the market: long side 0.30% a year (Sharpe 0.19), short side -0.26% (Sharpe -0.10; positive = its names lagged the market); long share 754%. Raw: long 8.17%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3628% | 3.05% | 0.83 | 0.35 |
| mid | -1713% | -1.44% | -0.55 | 0.36 |
| high | -1815% | -1.53% | -1.06 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SEDG@2015-03-26 | SEDG | -0.073% | -87.0% | 1449 |
| ADPT@2014-06-25 | ADPT | 0.066% | 79.0% | 442 |
| ESPR@2013-06-26 | ESPR | 0.065% | 77.5% | 1762 |
| STRP@2013-08-01 |  | -0.065% | -77.2% | 565 |
| SZI@2004-05-12 | XPO | -0.059% | -69.6% | 2370 |
| LCC@2005-09-27 | AAL | -0.058% | -69.5% | 2516 |
| ROKU@2017-09-28 | ROKU | -0.058% | -69.2% | 819 |
| PTCT@2013-06-20 | PTCT | -0.056% | -66.5% | 1826 |
| Z@2011-07-20 | Z | -0.052% | -61.9% | 2391 |
| CWH@2016-10-07 | CWH | -0.051% | -60.3% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00167 | 281.1% | 0.4693% | 55.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00233 | 171.6% | -0.4001% | -47.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00140 | 199.7% | -0.2799% | -33.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00220 | 112.4% | -0.2475% | -29.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00249 | -92.8% | 0.2308% | 27.5% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00174 | 120.1% | -0.2095% | -24.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00226 | 92.8% | -0.2092% | -24.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00131 | 151.2% | -0.1985% | -23.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00152 | 130.0% | -0.1978% | -23.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00229 | 85.8% | -0.1966% | -23.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.28

- Top 1% of name-days: 450% of the gross P&L (16% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.54% against -0.66%).
- Against the market: long side -0.01% a year (Sharpe -0.01), short side -0.71% (Sharpe -0.27; positive = its names lagged the market); long share 2%. Raw: long 7.86%, short -8.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -392% | 2.58% | 0.77 | 0.33 |
| mid | 263% | -1.74% | -0.83 | 0.37 |
| high | 228% | -1.50% | -1.03 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.077% | -11.7% | 1762 |
| STRP@2013-08-01 |  | -0.075% | 11.4% | 565 |
| CWEI@2004-01-02 |  | -0.063% | 9.6% | 1340 |
| HA@2004-01-02 | HA | -0.055% | 8.4% | 2370 |
| CWH@2016-10-07 | CWH | -0.054% | 8.2% | 1070 |
| CDLX@2018-02-09 | CDLX | -0.053% | 8.1% | 588 |
| MWK@2019-06-12 | ATER | 0.052% | -7.9% | 144 |
| SM@2004-01-02 | SM | 0.052% | -7.8% | 2307 |
| CD@2004-01-02 | CAR | -0.051% | 7.7% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.049% | 7.5% | 1449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00238 | 171.6% | -0.4090% | 6.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00117 | 281.1% | 0.3278% | -5.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00129 | 199.7% | -0.2582% | 3.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00187 | 130.0% | -0.2433% | 3.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00205 | 108.3% | -0.2224% | 3.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00142 | 151.2% | -0.2153% | 3.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00173 | 120.1% | -0.2076% | 3.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00103 | 193.5% | 0.1995% | -3.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00082 | 230.9% | 0.1902% | -2.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00209 | 86.9% | -0.1817% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.10 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **79,543**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
