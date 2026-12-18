# r2_sh13_long_seller_selloff_rebound__1530_vol

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; 15:30 form, only where today's 09:30-15:30 volume is at least 1.5 times its normal level (log against the mean log 09:30-15:30 volume of t-63 .. t-1); 0 elsewhere.

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.20 / 1.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 182% / 39% / -7% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.67 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.23 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.14 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 7.8% |
| cost-model cost a year | 2.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.28% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 0.94 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.11 | 0.94 |
| residual Sharpe after momentum and reversal | 0.90 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 1.20 | 1.02 |
| rank IC x 100 | 0.11 | 0.15 |
| IC t-stat | 0.67 | 1.05 |
| P&L t-stat, gross, unsmoothed | 3.23 | 2.90 |
| Sharpe, gross, best-net half-life | 0.37 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.11 |
| best-net half-life | 40 | 60 |
| style R² | 0.46 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.11 | **0.90** | 0.04 | 0.32 | 0.09 |
| unsmoothed (h0) | 1.11 | 0.90 | 0.04 | 0.32 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.16 | -0.13 | -0.01 | 0.00 | 0.12 | -0.40 | -0.47 | -0.07 | 0.06 | 0.15 | 0.25 | 0.24 | 0.24 | -0.03 | 0.46 | -1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.14 | 1.11 | -12.71% | 16.93% | 134.3% |
| 2 | -1.18 | 0.98 | -3.23% | 5.68% | 45.1% |
| 5 | -0.57 | 0.82 | -1.35% | 3.03% | 24.0% |
| 10 | -0.30 | 0.69 | -0.67% | 1.95% | 15.5% |
| 20 | -0.20 | 0.52 | -0.44% | 1.34% | 10.6% |
| 40 | -0.18 | 0.37 | -0.40% | 0.98% | 7.8% |
| 60 | -0.18 | 0.30 | -0.40% | 0.84% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | -0.06 | -0.20 | -0.18 | -0.06 | 0.20 | 0.22 | 0.16 | 0.05 | 0.26 | 0.10 | 0.08 | 0.29 | -0.01 | 0.14 | 0.36 | 0.22 | 0.17 | 0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.71 | 0.88 | -4.59 | 0.88 | -4.59 | 1.97 | 1.07 |
| 2013 | 0.50 | 1.31 | -4.78 | 1.31 | -4.78 | -0.22 | -1.11 |
| 2014 | 0.66 | -0.02 | -5.10 | -0.02 | -5.10 | -0.60 | -1.12 |
| 2015 | 0.96 | 1.77 | -2.65 | 1.77 | -2.65 | -0.52 | -1.08 |
| 2016 | -0.81 | 2.28 | -2.13 | 2.28 | -2.13 | 1.75 | 0.97 |
| 2017 | -0.43 | 1.21 | -3.51 | 1.21 | -3.51 | 0.35 | -0.55 |
| 2018 | -0.54 | 3.84 | -1.28 | 3.84 | -1.28 | 1.18 | 0.25 |
| 2019 | 0.09 | 1.09 | -3.48 | 1.09 | -3.48 | 0.92 | 0.07 |
| 2020 | 0.47 | -0.25 | -2.76 | -0.25 | -2.76 | -0.00 | -0.28 |
| 2021 | -0.50 | 0.63 | -3.39 | 0.63 | -3.39 | 1.03 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.11

- Top 1% of name-days: 182% of the gross P&L (39% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 4.67% against 4.47%).
- Against the market: long side 3.91% a year (Sharpe 0.91), short side 0.57% (Sharpe 0.42; positive = its names lagged the market); long share 87%. Raw: long 11.79%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 1.01% | 0.44 | 0.34 |
| mid | 44% | 1.97% | 0.84 | 0.34 |
| high | 33% | 1.49% | 0.78 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.090% | 2.0% | 1762 |
| BAS@2005-12-09 | BAS | -0.090% | -2.0% | 1383 |
| IMMU@2004-01-02 |  | 0.089% | 2.0% | 920 |
| DDS@2004-01-02 | DDS | 0.081% | 1.8% | 2517 |
| TBPH@2014-06-03 | TBPH | -0.081% | -1.8% | 1305 |
| SA@2004-04-20 | SA | -0.080% | -1.8% | 2392 |
| Z@2011-07-20 | Z | -0.080% | -1.8% | 2391 |
| X@2004-01-02 | X | -0.080% | -1.8% | 2517 |
| STRP@2013-08-01 |  | -0.080% | -1.8% | 559 |
| FRED@2004-01-02 | FRED | -0.080% | -1.8% | 1469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00772 | 108.0% | 0.8343% | 1.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00820 | 99.8% | 0.8181% | 1.8% |  |
| 2020-05-26 | CFCO@2016-07-20 | FG | 0.03023 | -25.1% | -0.7580% | -1.7% |  |
| 2021-12-28 | BBIO@2019-06-27 | BBIO | 0.04161 | 18.0% | 0.7496% | 1.7% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.01447 | -50.7% | -0.7339% | -1.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00838 | 74.1% | 0.6215% | 1.4% |  |
| 2019-02-22 | KPTI@2013-11-06 | KPTI | 0.01367 | -43.5% | -0.5942% | -1.3% |  |
| 2021-06-01 | NBR@2004-01-02 | NBR | 0.03780 | 15.5% | 0.5867% | 1.3% |  |
| 2020-10-08 | CYTK@2004-04-29 | CYTK | 0.01373 | -42.1% | -0.5788% | -1.3% |  |
| 2015-10-13 | HTWR@2009-02-25 | HTWR | 0.02819 | -20.0% | -0.5648% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.14 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **42,198**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
