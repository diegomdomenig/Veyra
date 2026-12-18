# r2_sh13_long_seller_selloff_rebound__1530_span

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; 15:30 form with the fall over d and today: dn from the close of d-1 to 15:30 of t (industry-relative, over sigma sqrt 2), A = a of d; the shorting day inside the fall.

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.53 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.06 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 126% / 16% / 3% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.43 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 74% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.22 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.43 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 11.3% |
| cost-model cost a year | 3.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.40% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.65 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.71 | 0.32 |
| residual Sharpe after momentum and reversal | 0.53 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.73 |
| rank IC x 100 | 0.06 | 0.23 |
| IC t-stat | 0.43 | 1.76 |
| P&L t-stat, gross, unsmoothed | 2.22 | 1.15 |
| Sharpe, gross, best-net half-life | 0.52 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.22 |
| best-net half-life | 40 | 20 |
| style R² | 0.53 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.96 | **0.53** | 0.03 | 0.55 | 0.61 |
| unsmoothed (h0) | 0.71 | 0.32 | 0.04 | 0.40 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.29 | 0.12 | -0.09 | 0.02 | 0.25 | -0.34 | -0.57 | -0.10 | -0.18 | 0.14 | 0.26 | 0.15 | 0.17 | -0.02 | 0.53 | -1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.20 | 0.71 | -11.84% | 13.60% | 107.9% |
| 2 | -1.43 | 0.96 | -3.74% | 6.01% | 47.7% |
| 5 | -0.69 | 0.92 | -1.67% | 3.65% | 29.0% |
| 10 | -0.35 | 0.86 | -0.81% | 2.55% | 20.2% |
| 20 | -0.21 | 0.71 | -0.47% | 1.86% | 14.7% |
| 40 | -0.19 | 0.52 | -0.44% | 1.42% | 11.3% |
| 60 | -0.24 | 0.38 | -0.57% | 1.25% | 9.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.11 | -0.19 | -0.26 | -0.26 | 0.03 | 0.05 | -0.01 | -0.09 | -0.02 | 0.03 | -0.08 | -0.05 | -0.05 | -0.04 | 0.14 | 0.07 | -0.03 | -0.22 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | 2.15 | -2.31 | 0.96 | -7.71 | 1.65 | 0.71 |
| 2013 | -0.09 | 1.74 | -3.20 | 0.33 | -8.36 | 0.14 | -1.19 |
| 2014 | -0.27 | -0.28 | -3.35 | -1.21 | -7.79 | -0.83 | -1.62 |
| 2015 | 1.17 | 0.90 | -2.17 | 1.80 | -4.58 | -1.71 | -2.31 |
| 2016 | 0.54 | 1.37 | -1.96 | 2.52 | -3.51 | 1.85 | 0.96 |
| 2017 | -0.02 | 2.33 | -1.77 | 1.90 | -5.35 | 1.48 | 0.29 |
| 2018 | -0.39 | 2.37 | -1.40 | 2.20 | -4.99 | 0.22 | -0.76 |
| 2019 | -0.88 | -0.84 | -4.16 | -1.14 | -8.01 | 1.94 | 0.82 |
| 2020 | 0.86 | 1.57 | 0.48 | 0.78 | -1.46 | 1.11 | 0.73 |
| 2021 | -0.18 | 0.32 | -1.55 | 0.13 | -4.22 | 0.64 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.96

- Top 1% of name-days: 126% of the gross P&L (16% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 2.63% against 2.51%).
- Against the market: long side 1.75% a year (Sharpe 0.77), short side 0.76% (Sharpe 0.89; positive = its names lagged the market); long share 70%. Raw: long 9.63%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.22% | 0.20 | 0.32 |
| mid | 48% | 1.20% | 1.00 | 0.34 |
| high | 44% | 1.10% | 0.91 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TCK@2006-06-29 | TECK | 0.038% | 1.5% | 2432 |
| CVEw@2009-11-17 | CVE | -0.035% | -1.4% | 2306 |
| MAT@2004-01-02 | MAT | 0.035% | 1.4% | 2517 |
| VVI@2004-01-02 | VVI | -0.034% | -1.4% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.034% | 1.3% | 1738 |
| PCR@2004-01-02 | TPC | 0.033% | 1.3% | 2517 |
| HP@2004-01-02 | HP | 0.032% | 1.3% | 2517 |
| COLL@2015-05-07 | COLL | 0.032% | 1.3% | 1006 |
| BTE@2006-03-27 | BTE | -0.030% | -1.2% | 982 |
| OSG@2004-01-02 | OSG | -0.029% | -1.2% | 210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00563 | -54.0% | -0.3038% | -1.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00268 | 99.8% | 0.2674% | 1.1% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00299 | 77.5% | 0.2317% | 0.9% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00427 | 52.9% | 0.2259% | 0.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00255 | 86.9% | 0.2216% | 0.9% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00373 | -58.4% | -0.2178% | -0.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00213 | 101.1% | 0.2158% | 0.9% |  |
| 2020-03-30 | OMI@2004-01-02 | OMI | 0.00402 | 52.3% | 0.2101% | 0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00167 | 124.5% | 0.2081% | 0.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00235 | 87.3% | 0.2051% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.71

- Top 1% of name-days: 129% of the gross P&L (20% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 2.04% against 2.01%).
- Against the market: long side 1.05% a year (Sharpe 0.38), short side 0.96% (Sharpe 0.95; positive = its names lagged the market); long share 52%. Raw: long 8.93%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.25% | 0.19 | 0.33 |
| mid | 50% | 1.01% | 0.74 | 0.34 |
| high | 37% | 0.75% | 0.60 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | -0.055% | -2.7% | 1382 |
| TCK@2006-06-29 | TECK | 0.054% | 2.7% | 2432 |
| GES@2004-01-02 | GES | 0.052% | 2.6% | 2517 |
| ASPS@2009-08-10 | ASPS | -0.047% | -2.4% | 2152 |
| ESPR@2013-06-26 | ESPR | 0.047% | 2.3% | 1761 |
| KPTI@2013-11-06 | KPTI | -0.045% | -2.2% | 1676 |
| OSTK@2004-01-02 | OSTK | -0.045% | -2.2% | 2172 |
| ABFS@2004-01-02 | ARCB | 0.045% | 2.2% | 2516 |
| TRGP@2010-12-07 | TRGP | -0.042% | -2.1% | 2517 |
| NVRO@2014-11-06 | NVRO | 0.041% | 2.0% | 1551 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00398 | 99.8% | 0.3975% | 2.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00275 | 124.5% | 0.3422% | 1.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00297 | 108.0% | 0.3210% | 1.6% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00363 | 86.9% | 0.3155% | 1.6% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00507 | 57.0% | 0.2889% | 1.4% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00353 | 74.1% | 0.2614% | 1.3% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00483 | -54.0% | -0.2608% | -1.3% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00375 | 62.9% | 0.2360% | 1.2% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00351 | -64.1% | -0.2248% | -1.1% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00358 | 60.8% | 0.2177% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.13 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **42,142**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
