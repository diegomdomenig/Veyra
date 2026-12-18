# r2_sh13_long_seller_selloff_rebound__1530_hvfall_lowa

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; 15:30: max(-a of d, 0) on names that fell (industry-relative) to 15:30 today on at least 1.5 times normal 09:30-15:30 volume, not weighted by the size of the fall; 0 elsewhere (a high-volume fall the short sellers stayed out of).

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.56** |
| Sharpe, gross, unsmoothed | 1.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.38 / 1.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.68 / 1.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 158% / 35% / -0% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.71 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0030 / 1.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.40 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 6.7% |
| cost-model cost a year | 2.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 0.29% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.56 | 1.33 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.56 | 1.33 |
| residual Sharpe after momentum and reversal | 1.38 | 1.20 |
| Sharpe, gross, returns clipped at ±30% | 1.68 | 1.43 |
| rank IC x 100 | 0.26 | 0.17 |
| IC t-stat | 1.71 | 1.26 |
| P&L t-stat, gross, unsmoothed | 4.43 | 3.96 |
| Sharpe, gross, best-net half-life | 0.40 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.48 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.56 | **1.38** | 0.03 | 0.24 | 0.08 |
| unsmoothed (h0) | 1.56 | 1.38 | 0.03 | 0.24 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.07 | -0.29 | 0.04 | 0.00 | -0.03 | -0.49 | -0.35 | -0.09 | 0.13 | 0.18 | 0.26 | 0.31 | 0.27 | -0.11 | 0.48 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.40 | 1.56 | -11.18% | 16.06% | 127.4% |
| 2 | -1.07 | 1.39 | -2.53% | 5.56% | 44.1% |
| 5 | -0.46 | 1.10 | -0.98% | 3.03% | 24.1% |
| 10 | -0.24 | 0.85 | -0.50% | 1.98% | 15.7% |
| 20 | -0.17 | 0.61 | -0.35% | 1.37% | 10.9% |
| 40 | -0.12 | 0.46 | -0.26% | 1.00% | 7.9% |
| 60 | -0.10 | 0.40 | -0.21% | 0.85% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.10 | -0.06 | -0.11 | -0.02 | 0.20 | 0.28 | 0.22 | 0.06 | 0.29 | 0.16 | 0.07 | 0.35 | -0.01 | 0.20 | 0.37 | 0.24 | 0.26 | 0.09 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.92 | 2.55 | -3.54 | 2.55 | -3.54 | 2.43 | 1.66 |
| 2013 | 0.52 | 1.99 | -4.96 | 1.99 | -4.96 | -0.35 | -1.14 |
| 2014 | 0.87 | 1.12 | -4.52 | 1.12 | -4.52 | -0.07 | -0.59 |
| 2015 | 0.91 | 2.89 | -2.36 | 2.89 | -2.36 | -0.33 | -0.82 |
| 2016 | -0.83 | 2.29 | -2.91 | 2.29 | -2.91 | 1.44 | 0.77 |
| 2017 | -0.12 | 1.55 | -3.99 | 1.55 | -3.99 | 0.25 | -0.52 |
| 2018 | 0.02 | 3.17 | -2.78 | 3.17 | -2.78 | 0.98 | 0.24 |
| 2019 | -0.06 | 2.06 | -2.92 | 2.06 | -2.92 | 1.05 | 0.33 |
| 2020 | 0.65 | -0.61 | -3.65 | -0.61 | -3.65 | -0.27 | -0.53 |
| 2021 | -0.23 | 1.08 | -3.71 | 1.08 | -3.71 | 0.92 | 0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.56

- Top 1% of name-days: 158% of the gross P&L (35% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.68 (return a year 5.37% against 5.13%).
- Against the market: long side 4.68% a year (Sharpe 1.34), short side 0.45% (Sharpe 0.36; positive = its names lagged the market); long share 91%. Raw: long 12.57%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 1.24% | 0.64 | 0.35 |
| mid | 45% | 2.31% | 1.20 | 0.34 |
| high | 31% | 1.58% | 1.00 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | -0.082% | -1.6% | 2517 |
| Z@2011-07-20 | Z | -0.080% | -1.6% | 2391 |
| AKBA@2014-03-20 | AKBA | -0.075% | -1.5% | 168 |
| DDS@2004-01-02 | DDS | 0.073% | 1.4% | 2517 |
| ANGI@2011-11-17 | ANGI | 0.071% | 1.4% | 1999 |
| EFII@2004-01-02 |  | 0.069% | 1.4% | 1900 |
| MTSC@2004-01-02 |  | 0.068% | 1.3% | 2175 |
| COMM@2013-10-25 | COMM | -0.066% | -1.3% | 1803 |
| GWB@2014-10-15 | GWB | -0.065% | -1.3% | 1574 |
| CHUY@2012-07-24 | CHUY | 0.064% | 1.3% | 2076 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.01034 | -73.5% | -0.7596% | -1.5% |  |
| 2020-05-26 | CFCO@2016-07-20 | FG | 0.02712 | -25.1% | -0.6798% | -1.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00632 | 99.8% | 0.6311% | 1.2% |  |
| 2014-06-03 | ZQK@2004-01-02 | ZQK | 0.01414 | -41.1% | -0.5813% | -1.1% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.01130 | -50.7% | -0.5731% | -1.1% |  |
| 2019-02-22 | KPTI@2013-11-06 | KPTI | 0.01109 | -43.5% | -0.4820% | -0.9% |  |
| 2015-04-01 | DYAX@2004-01-02 | DYAX | 0.00894 | 53.7% | 0.4799% | 0.9% |  |
| 2020-12-09 | MTSC@2004-01-02 | MTSC | 0.00924 | 51.8% | 0.4791% | 0.9% |  |
| 2015-01-02 | LOCK@2012-10-03 | LOCK | 0.03245 | -14.2% | -0.4593% | -0.9% |  |
| 2018-12-26 | PRGO@2004-01-02 | PRGO | 0.03786 | 11.5% | 0.4357% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.22 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **43,752**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
