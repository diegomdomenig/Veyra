# r2_sh13_long_seller_selloff_rebound__two_xea

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; w = 3 two-sided dn * (-A), earnings windows (t-4 .. t) out.

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.37** |
| Sharpe, gross, unsmoothed | 1.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.23 / 1.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.56 / 1.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 21% / -1% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.00 |
| IC t-stat (Newey-West, 10 lags) | 0.01 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.63 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 7.6% |
| cost-model cost a year | 2.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.22% / 0.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.37 | 1.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.37 | 1.34 |
| residual Sharpe after momentum and reversal | 1.23 | 1.24 |
| Sharpe, gross, returns clipped at ±30% | 1.56 | 1.51 |
| rank IC x 100 | 0.00 | 0.11 |
| IC t-stat | 0.01 | 1.65 |
| P&L t-stat, gross, unsmoothed | 4.10 | 4.27 |
| Sharpe, gross, best-net half-life | 0.84 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.37 | **1.23** | 0.03 | 0.08 | 0.03 |
| unsmoothed (h0) | 1.37 | 1.23 | 0.03 | 0.08 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.06 | -0.02 | -0.03 | 0.03 | -0.10 | 0.18 | -0.20 | 0.17 | 0.11 | -0.07 | -0.08 | -0.03 | -0.07 | 0.06 | 0.12 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.63 | 1.37 | -9.98% | 12.15% | 96.5% |
| 2 | -3.05 | 0.79 | -4.49% | 5.41% | 42.9% |
| 5 | -1.41 | 0.80 | -1.98% | 2.85% | 22.6% |
| 10 | -0.76 | 0.79 | -1.06% | 1.92% | 15.3% |
| 20 | -0.34 | 0.79 | -0.49% | 1.38% | 11.0% |
| 40 | -0.05 | 0.81 | -0.07% | 1.08% | 8.5% |
| 60 | 0.10 | 0.84 | 0.17% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.06 | -0.16 | -0.04 | 0.00 | 0.00 | 0.01 | -0.03 | 0.05 | 0.06 | 0.15 | 0.07 | -0.01 | 0.07 | 0.01 | 0.02 | -0.09 | -0.11 | -0.11 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 2.72 | -4.08 | 2.72 | -4.08 | 1.67 | 1.10 |
| 2013 | 0.07 | 3.60 | -5.45 | 3.60 | -5.45 | 0.87 | -0.24 |
| 2014 | 0.18 | 1.43 | -6.18 | 1.43 | -6.18 | 1.03 | 0.15 |
| 2015 | 0.16 | 1.01 | -6.27 | 1.01 | -6.27 | -0.09 | -1.05 |
| 2016 | 0.16 | 1.22 | -6.88 | 1.22 | -6.88 | 1.38 | 0.45 |
| 2017 | 0.17 | 3.19 | -5.28 | 3.19 | -5.28 | 0.91 | -0.05 |
| 2018 | -0.21 | -0.07 | -7.32 | -0.07 | -7.32 | 0.81 | -0.06 |
| 2019 | -0.01 | 0.07 | -7.03 | 0.07 | -7.03 | 1.93 | 1.16 |
| 2020 | 0.22 | 1.29 | -3.79 | 1.29 | -3.79 | -0.33 | -0.87 |
| 2021 | -0.54 | 0.36 | -5.70 | 0.36 | -5.70 | 0.83 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.37

- Top 1% of name-days: 80% of the gross P&L (21% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.56 (return a year 2.63% against 2.42%).
- Against the market: long side 2.96% a year (Sharpe 1.20), short side -0.55% (Sharpe -0.25; positive = its names lagged the market); long share 123%. Raw: long 10.84%, short -8.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.13% | 0.11 | 0.33 |
| mid | 35% | 0.86% | 0.71 | 0.34 |
| high | 59% | 1.44% | 1.50 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.070% | -2.9% | 1200 |
| SPWRA@2008-09-30 | SPWR | 0.065% | 2.7% | 2140 |
| STRP@2013-08-01 |  | -0.057% | -2.4% | 517 |
| BAS@2005-12-09 | BAS | -0.055% | -2.3% | 1295 |
| GME@2004-01-02 | GME | 0.055% | 2.3% | 2114 |
| LXU@2004-01-02 | LXU | -0.050% | -2.1% | 1472 |
| GES@2004-01-02 | GES | 0.048% | 2.0% | 2317 |
| MAT@2004-01-02 | MAT | 0.047% | 1.9% | 2317 |
| EROS@2013-11-13 | EROS | 0.046% | 1.9% | 960 |
| ERF@2004-01-02 | ERF | -0.044% | -1.8% | 1883 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00331 | 145.0% | -0.4801% | -2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00307 | 146.0% | -0.4479% | -1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00273 | 151.2% | -0.4129% | -1.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00331 | 99.8% | 0.3301% | 1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00252 | 130.4% | -0.3288% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00169 | 193.5% | -0.3267% | -1.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00330 | -89.9% | -0.2969% | -1.2% | yes |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00208 | 140.1% | 0.2919% | 1.2% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00345 | 84.4% | -0.2910% | -1.2% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00366 | 77.5% | 0.2834% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | 0.17 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **43,528**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
