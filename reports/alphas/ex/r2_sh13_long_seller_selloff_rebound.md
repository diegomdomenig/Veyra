# r2_sh13_long_seller_selloff_rebound

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; w = 3 sessions (the catalogue's construction, z transform).

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.28** |
| Sharpe, gross, unsmoothed | 1.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.04 / 1.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.35 / 1.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 150% / 19% / 1% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -1.39 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.22 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.49 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 9.2% |
| cost-model cost a year | 3.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.35% / 0.28% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.28 | 1.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.28 | 1.06 |
| residual Sharpe after momentum and reversal | 1.04 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 1.35 | 1.11 |
| rank IC x 100 | -0.17 | 0.14 |
| IC t-stat | -1.39 | 1.14 |
| P&L t-stat, gross, unsmoothed | 3.22 | 3.16 |
| Sharpe, gross, best-net half-life | 0.71 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.09 |
| best-net half-life | 40 | 20 |
| style R² | 0.45 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.28 | **1.04** | 0.02 | 0.53 | 0.59 |
| unsmoothed (h0) | 1.28 | 1.04 | 0.02 | 0.53 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.27 | 0.05 | -0.10 | 0.04 | 0.22 | -0.39 | -0.47 | -0.12 | -0.17 | 0.18 | 0.26 | 0.18 | 0.20 | -0.06 | 0.45 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.49 | 1.28 | -6.51% | 9.60% | 76.2% |
| 2 | -0.98 | 1.09 | -2.31% | 4.61% | 36.6% |
| 5 | -0.39 | 1.02 | -0.86% | 2.86% | 22.7% |
| 10 | -0.06 | 1.00 | -0.13% | 2.01% | 16.0% |
| 20 | 0.08 | 0.88 | 0.17% | 1.48% | 11.8% |
| 40 | 0.10 | 0.71 | 0.23% | 1.15% | 9.2% |
| 60 | 0.07 | 0.60 | 0.18% | 1.02% | 8.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.20 | -0.24 | -0.10 | 0.01 | 0.02 | -0.03 | -0.07 | 0.01 | 0.03 | 0.05 | -0.09 | -0.12 | 0.05 | 0.08 | 0.01 | -0.12 | -0.24 | -0.25 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 3.09 | -2.47 | 3.09 | -2.47 | 2.12 | 1.54 |
| 2013 | -0.01 | 3.82 | -3.58 | 3.82 | -3.58 | 0.41 | -0.77 |
| 2014 | -0.49 | 0.55 | -4.59 | 0.55 | -4.59 | -0.11 | -0.83 |
| 2015 | 0.02 | 0.70 | -4.03 | 0.70 | -4.03 | -1.52 | -2.05 |
| 2016 | -0.16 | 0.45 | -4.69 | 0.45 | -4.69 | 1.90 | 1.10 |
| 2017 | -0.13 | 2.27 | -3.91 | 2.27 | -3.91 | 0.83 | -0.12 |
| 2018 | -0.07 | 2.16 | -3.36 | 2.16 | -3.36 | 0.12 | -0.71 |
| 2019 | -0.58 | -0.21 | -5.57 | -0.21 | -5.57 | 2.97 | 2.04 |
| 2020 | 0.08 | 2.27 | 0.49 | 2.27 | 0.49 | 0.63 | 0.28 |
| 2021 | -0.29 | -0.08 | -3.14 | -0.08 | -3.14 | 1.14 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.28

- Top 1% of name-days: 150% of the gross P&L (19% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 3.34% against 3.34%).
- Against the market: long side 3.01% a year (Sharpe 1.14), short side 0.33% (Sharpe 0.33; positive = its names lagged the market); long share 90%. Raw: long 10.89%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.49% | 0.44 | 0.33 |
| mid | 44% | 1.45% | 1.11 | 0.34 |
| high | 42% | 1.39% | 1.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SLCA@2012-02-01 | SLCA | 0.051% | 1.5% | 1734 |
| PCR@2004-01-02 | TPC | 0.045% | 1.3% | 2517 |
| GES@2004-01-02 | GES | 0.043% | 1.3% | 2517 |
| YELL@2004-01-02 | YRCW | -0.038% | -1.1% | 1383 |
| MPET@2004-01-02 | TELL | -0.037% | -1.1% | 519 |
| MXWL@2004-01-02 | MXWL | -0.037% | -1.1% | 901 |
| VVI@2004-01-02 | VVI | -0.036% | -1.1% | 2442 |
| TRGP@2010-12-07 | TRGP | 0.036% | 1.1% | 2517 |
| VKTX@2015-04-29 | VKTX | 0.036% | 1.1% | 416 |
| LXU@2004-01-02 | LXU | -0.035% | -1.1% | 1592 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00250 | 140.1% | 0.3502% | 1.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00346 | 99.8% | 0.3449% | 1.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00312 | 101.1% | 0.3155% | 0.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00350 | -89.9% | -0.3144% | -0.9% | yes |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00328 | 86.9% | 0.2853% | 0.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00321 | 87.3% | 0.2800% | 0.8% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00355 | 77.5% | 0.2753% | 0.8% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00389 | -61.9% | -0.2407% | -0.7% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00364 | -62.2% | -0.2264% | -0.7% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00414 | 52.9% | 0.2189% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | -0.02 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **41,414**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
