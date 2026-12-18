# r2_sh13_long_seller_selloff_rebound__1530_two

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; 15:30 form, two-sided: dn * (-a of d).

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.21** |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.12 / 1.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.38 / 1.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 22% / -4% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.05 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | -10.45 |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -2.49 |
| annual return, net of 5 bps | -1.17% |
| daily turnover | 11.0% |
| cost-model cost a year | 4.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.21 | 1.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.21 | 1.15 |
| residual Sharpe after momentum and reversal | 1.12 | 1.08 |
| Sharpe, gross, returns clipped at ±30% | 1.38 | 1.31 |
| rank IC x 100 | 0.00 | -0.01 |
| IC t-stat | 0.05 | -0.13 |
| P&L t-stat, gross, unsmoothed | 3.43 | 3.50 |
| Sharpe, gross, best-net half-life | 0.29 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 | -0.64 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.21 | **1.12** | -0.02 | 0.07 | 0.03 |
| unsmoothed (h0) | 1.21 | 1.12 | -0.02 | 0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.14 | -0.05 | -0.02 | 0.03 | -0.05 | -0.03 | -0.11 | -0.06 | 0.11 | 0.00 | -0.02 | -0.02 | -0.02 | 0.00 | 0.06 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.45 | 1.21 | -17.76% | 19.56% | 155.2% |
| 2 | -4.74 | 0.90 | -6.33% | 7.29% | 57.8% |
| 5 | -2.85 | 0.58 | -3.59% | 4.07% | 32.3% |
| 10 | -1.94 | 0.41 | -2.45% | 2.72% | 21.6% |
| 20 | -1.34 | 0.31 | -1.78% | 1.95% | 15.5% |
| 40 | -0.92 | 0.29 | -1.35% | 1.53% | 12.1% |
| 60 | -0.73 | 0.29 | -1.17% | 1.38% | 11.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.09 | -0.02 | -0.03 | -0.08 | -0.07 | 0.08 | 0.07 | -0.01 | 0.01 | 0.11 | 0.08 | 0.12 | 0.11 | 0.04 | 0.13 | 0.10 | 0.06 | -0.01 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 1.51 | -11.29 | 1.51 | -11.29 | 0.20 | -0.64 |
| 2013 | -0.03 | 2.64 | -12.09 | 2.64 | -12.09 | 1.16 | -0.25 |
| 2014 | -0.17 | 0.75 | -11.14 | 0.75 | -11.14 | 0.14 | -0.85 |
| 2015 | 0.59 | 2.84 | -9.19 | 2.84 | -9.19 | -1.10 | -2.30 |
| 2016 | 0.13 | 2.82 | -9.54 | 2.82 | -9.54 | 0.41 | -0.93 |
| 2017 | 0.02 | 3.23 | -10.08 | 3.23 | -10.08 | 1.21 | -0.16 |
| 2018 | -0.19 | 1.02 | -12.23 | 1.02 | -12.23 | 1.55 | 0.46 |
| 2019 | -0.28 | -0.99 | -12.67 | -0.99 | -12.67 | 0.24 | -0.84 |
| 2020 | 0.30 | 0.38 | -7.90 | 0.38 | -7.90 | -0.50 | -1.27 |
| 2021 | -0.31 | -0.75 | -11.31 | -0.75 | -11.31 | 0.40 | -0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.21

- Top 1% of name-days: 96% of the gross P&L (22% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.38 (return a year 2.21% against 2.05%).
- Against the market: long side 0.73% a year (Sharpe 0.31), short side 1.33% (Sharpe 0.58; positive = its names lagged the market); long share 35%. Raw: long 8.61%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | -0.47% | -0.41 | 0.33 |
| mid | 57% | 1.17% | 1.03 | 0.34 |
| high | 66% | 1.35% | 1.42 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TCK@2006-06-29 | TECK | 0.053% | 2.6% | 2434 |
| KPTI@2013-11-06 | KPTI | -0.051% | -2.5% | 1678 |
| KRA@2009-12-17 | KRA | -0.050% | -2.5% | 2516 |
| SAGE@2014-07-18 | SAGE | 0.048% | 2.4% | 1636 |
| LE@2014-04-07 | LE | -0.044% | -2.2% | 1700 |
| EPZM@2013-05-31 | EPZM | -0.042% | -2.1% | 1784 |
| PBF@2012-12-13 | PBF | 0.041% | 2.0% | 1974 |
| AIR@2004-01-02 | AIR | -0.041% | -2.0% | 2513 |
| TCB@2004-01-02 |  | -0.041% | -2.0% | 2374 |
| NITE@2004-01-02 | KCG | 0.040% | 2.0% | 170 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00301 | 199.7% | -0.6011% | -2.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00333 | 99.8% | 0.3326% | 1.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00339 | 92.6% | -0.3137% | -1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00210 | 146.0% | -0.3073% | -1.5% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00350 | 80.4% | -0.2814% | -1.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00257 | 108.0% | 0.2773% | 1.4% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00347 | 79.9% | -0.2772% | -1.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00313 | 86.9% | -0.2720% | -1.3% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00367 | 71.9% | -0.2637% | -1.3% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00315 | 83.4% | -0.2626% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | 0.10 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **42,086**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
