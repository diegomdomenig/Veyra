# r2_sh13_long_seller_selloff_rebound__1530_vol125

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; 15:30 form, volume at least 1.25 times normal (threshold plateau).

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.36** |
| Sharpe, gross, unsmoothed | 1.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.15 / 1.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.47 / 1.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 145% / 33% / 6% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.70 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0032 / 1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.10 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.36 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 8.6% |
| cost-model cost a year | 2.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.37% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.36 | 1.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.36 | 1.13 |
| residual Sharpe after momentum and reversal | 1.15 | 0.97 |
| Sharpe, gross, returns clipped at ±30% | 1.47 | 1.21 |
| rank IC x 100 | 0.11 | 0.15 |
| IC t-stat | 0.70 | 1.19 |
| P&L t-stat, gross, unsmoothed | 4.10 | 3.65 |
| Sharpe, gross, best-net half-life | 0.45 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.09 |
| best-net half-life | 40 | 60 |
| style R² | 0.49 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.36 | **1.15** | 0.04 | 0.32 | 0.12 |
| unsmoothed (h0) | 1.36 | 1.15 | 0.04 | 0.32 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.19 | -0.09 | -0.02 | 0.00 | 0.13 | -0.42 | -0.49 | -0.09 | 0.03 | 0.15 | 0.27 | 0.23 | 0.24 | -0.04 | 0.49 | -1.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.36 | 1.36 | -11.84% | 16.38% | 130.0% |
| 2 | -1.18 | 1.10 | -3.10% | 5.75% | 45.6% |
| 5 | -0.59 | 0.90 | -1.35% | 3.16% | 25.1% |
| 10 | -0.31 | 0.76 | -0.67% | 2.09% | 16.6% |
| 20 | -0.19 | 0.59 | -0.41% | 1.46% | 11.6% |
| 40 | -0.15 | 0.45 | -0.33% | 1.08% | 8.6% |
| 60 | -0.15 | 0.36 | -0.35% | 0.93% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | -0.04 | -0.29 | -0.22 | -0.20 | 0.09 | 0.26 | 0.13 | -0.01 | 0.08 | 0.11 | -0.00 | 0.23 | -0.05 | 0.03 | 0.30 | 0.18 | 0.24 | -0.10 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 1.57 | -4.23 | 1.57 | -4.23 | 1.69 | 0.74 |
| 2013 | 0.77 | 1.92 | -5.26 | 1.92 | -5.26 | -0.16 | -1.10 |
| 2014 | 0.28 | -0.09 | -5.98 | -0.09 | -5.98 | -0.64 | -1.22 |
| 2015 | 1.00 | 2.06 | -3.28 | 2.06 | -3.28 | -0.53 | -1.11 |
| 2016 | -0.60 | 2.34 | -2.64 | 2.34 | -2.64 | 1.65 | 0.80 |
| 2017 | -0.26 | 1.63 | -4.15 | 1.63 | -4.15 | 0.72 | -0.26 |
| 2018 | -0.75 | 3.36 | -2.22 | 3.36 | -2.22 | 1.03 | 0.07 |
| 2019 | 0.29 | 1.41 | -4.23 | 1.41 | -4.23 | 1.86 | 0.94 |
| 2020 | 0.89 | 0.50 | -2.06 | 0.50 | -2.06 | 0.11 | -0.18 |
| 2021 | -0.89 | 0.80 | -3.75 | 0.80 | -3.75 | 1.11 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.36

- Top 1% of name-days: 145% of the gross P&L (33% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.47 (return a year 4.94% against 4.80%).
- Against the market: long side 4.06% a year (Sharpe 1.09), short side 0.74% (Sharpe 0.61; positive = its names lagged the market); long share 85%. Raw: long 11.94%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 1.36% | 0.71 | 0.34 |
| mid | 43% | 2.06% | 1.05 | 0.34 |
| high | 29% | 1.38% | 0.83 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MSTR@2004-01-02 | MSTR | 0.085% | 1.8% | 2478 |
| IMMU@2004-01-02 |  | 0.076% | 1.6% | 920 |
| BAS@2005-12-09 | BAS | -0.073% | -1.5% | 1383 |
| HNR@2004-01-02 | HNR | 0.073% | 1.5% | 311 |
| PBYI@2012-10-19 | PBYI | 0.067% | 1.4% | 1951 |
| JWN@2004-01-02 | JWN | -0.067% | -1.4% | 2517 |
| HOGS@2007-12-27 |  | 0.065% | 1.4% | 373 |
| DY@2004-01-02 | DY | 0.065% | 1.3% | 2517 |
| CAND@2004-01-02 | ICON | -0.064% | -1.3% | 1469 |
| GES@2004-01-02 | GES | 0.062% | 1.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-28 | MSTR@2004-01-02 | MSTR | 0.04786 | 14.7% | 0.7030% | 1.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00673 | 99.8% | 0.6719% | 1.4% |  |
| 2020-05-26 | CFCO@2016-07-20 | FG | 0.02641 | -25.1% | -0.6621% | -1.4% |  |
| 2012-11-26 | HOGS@2007-12-27 | HOGS | 0.04255 | 15.1% | 0.6426% | 1.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00566 | 108.0% | 0.6118% | 1.3% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00685 | 86.9% | 0.5947% | 1.2% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.01018 | -50.7% | -0.5161% | -1.1% |  |
| 2021-12-28 | BBIO@2019-06-27 | BBIO | 0.02748 | 18.0% | 0.4950% | 1.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00616 | 74.1% | 0.4565% | 1.0% |  |
| 2019-02-22 | KPTI@2013-11-06 | KPTI | 0.01023 | -43.5% | -0.4450% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.13 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **43,150**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
