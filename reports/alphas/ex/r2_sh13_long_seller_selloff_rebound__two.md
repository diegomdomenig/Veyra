# r2_sh13_long_seller_selloff_rebound__two

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; w = 3, the catalogue's two-sided form dn * (-A): fallers on heavy shorting score below 0 (the old continuation half).

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.00 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.33 / 1.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 82% / 21% / 3% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.29 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.04 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 7.8% |
| cost-model cost a year | 2.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / -0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 1.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.14 | 1.13 |
| residual Sharpe after momentum and reversal | 1.00 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 1.33 | 1.31 |
| rank IC x 100 | -0.02 | 0.08 |
| IC t-stat | -0.29 | 1.26 |
| P&L t-stat, gross, unsmoothed | 3.48 | 3.69 |
| Sharpe, gross, best-net half-life | 0.70 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.14 | **1.00** | 0.03 | 0.07 | 0.03 |
| unsmoothed (h0) | 1.14 | 1.00 | 0.03 | 0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.09 | -0.04 | -0.02 | 0.04 | -0.10 | 0.20 | -0.20 | 0.17 | 0.14 | -0.10 | -0.10 | -0.04 | -0.07 | 0.08 | 0.14 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.04 | 1.14 | -10.24% | 11.91% | 94.5% |
| 2 | -3.14 | 0.60 | -4.59% | 5.21% | 41.4% |
| 5 | -1.79 | 0.55 | -2.50% | 3.01% | 23.9% |
| 10 | -1.04 | 0.58 | -1.45% | 2.01% | 16.0% |
| 20 | -0.57 | 0.60 | -0.82% | 1.43% | 11.4% |
| 40 | -0.22 | 0.65 | -0.35% | 1.10% | 8.8% |
| 60 | -0.04 | 0.70 | -0.07% | 0.98% | 7.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.04 | -0.16 | -0.06 | -0.04 | 0.02 | 0.03 | 0.00 | 0.03 | 0.05 | 0.12 | 0.05 | 0.02 | 0.13 | 0.05 | 0.05 | -0.08 | -0.09 | -0.08 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 2.49 | -5.17 | 2.49 | -5.17 | 1.79 | 1.19 |
| 2013 | 0.20 | 3.38 | -5.95 | 3.38 | -5.95 | 0.45 | -0.67 |
| 2014 | 0.23 | 1.68 | -6.35 | 1.68 | -6.35 | 1.15 | 0.23 |
| 2015 | 0.08 | 1.06 | -6.76 | 1.06 | -6.76 | -0.39 | -1.39 |
| 2016 | 0.09 | 1.14 | -6.89 | 1.14 | -6.89 | 1.18 | 0.27 |
| 2017 | 0.06 | 2.79 | -5.89 | 2.79 | -5.89 | 0.45 | -0.56 |
| 2018 | -0.15 | 0.05 | -7.05 | 0.05 | -7.05 | 0.70 | -0.20 |
| 2019 | -0.01 | 0.16 | -7.49 | 0.16 | -7.49 | 1.77 | 1.01 |
| 2020 | 0.20 | 0.83 | -4.15 | 0.83 | -4.15 | -0.55 | -1.07 |
| 2021 | -0.71 | -0.60 | -6.69 | -0.60 | -6.69 | 0.82 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.14

- Top 1% of name-days: 82% of the gross P&L (21% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.33 (return a year 2.14% against 1.92%).
- Against the market: long side 2.58% a year (Sharpe 1.08), short side -0.67% (Sharpe -0.30; positive = its names lagged the market); long share 135%. Raw: long 10.46%, short -8.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.06% | 0.05 | 0.33 |
| mid | 32% | 0.62% | 0.54 | 0.34 |
| high | 65% | 1.25% | 1.36 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.070% | -3.6% | 1307 |
| STRP@2013-08-01 |  | -0.052% | -2.7% | 562 |
| MAT@2004-01-02 | MAT | 0.051% | 2.6% | 2517 |
| BAS@2005-12-09 | BAS | -0.050% | -2.6% | 1380 |
| GME@2004-01-02 | GME | 0.044% | 2.3% | 2279 |
| EROS@2013-11-13 | EROS | 0.044% | 2.3% | 960 |
| SSP@2004-01-02 | SSP | 0.042% | 2.2% | 2052 |
| SPWRA@2008-09-30 | SPWR | 0.040% | 2.1% | 2325 |
| PCR@2004-01-02 | TPC | 0.040% | 2.1% | 2517 |
| ERF@2004-01-02 | ERF | -0.039% | -2.0% | 1883 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00329 | 145.0% | -0.4763% | -2.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00295 | 146.0% | -0.4303% | -2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00265 | 151.2% | -0.4000% | -2.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00329 | 99.8% | 0.3281% | 1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00164 | 193.5% | -0.3169% | -1.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00353 | 84.4% | -0.2978% | -1.5% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00327 | -89.9% | -0.2941% | -1.5% | yes |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00207 | 140.1% | 0.2897% | 1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00209 | 130.4% | -0.2727% | -1.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00310 | -87.3% | 0.2708% | 1.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | 0.11 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **41,540**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
