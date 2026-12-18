# r2_sh13_long_seller_selloff_rebound__1530_hvfall_lowa

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; 15:30: max(-a of d, 0) on names that fell (industry-relative) to 15:30 today on at least 1.5 times normal 09:30-15:30 volume, not weighted by the size of the fall; 0 elsewhere (a high-volume fall the short sellers stayed out of).

Family SH, catalogue idea SH13; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.78** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 2.04 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 2.11 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 14% / -23% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0062 / 1.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.28 |
| Sharpe, net, traded one session later | 1.26 |
| Sharpe, net of the cost model ($100M) | 0.59 |
| annual return, net of 5 bps | 2.84% |
| daily turnover | 6.7% |
| cost-model cost a year | 2.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.10% / 1.88% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.78 | 1.45 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.32 | 0.42 |
| residual Sharpe after momentum and reversal | 2.04 | 1.59 |
| Sharpe, gross, returns clipped at ±30% | 2.11 | 1.64 |
| rank IC x 100 | 0.46 | 0.31 |
| IC t-stat | 1.23 | 0.97 |
| P&L t-stat, gross, unsmoothed | 0.41 | 0.59 |
| Sharpe, gross, best-net half-life | 1.78 | 1.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.28 | 1.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.78 | **2.04** | -0.16 | 0.12 | 0.20 |
| unsmoothed (h0) | 0.32 | 0.28 | 0.04 | 0.21 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.03 | -0.21 | 0.02 | -0.12 | -0.01 | -0.42 | -0.27 | 0.02 | 0.16 | -0.00 | 0.19 | 0.12 | 0.20 | -0.09 | 0.37 | 1.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.07 | 0.32 | -14.85% | 15.78% | 125.2% |
| 2 | -1.39 | 0.76 | -3.71% | 5.51% | 43.7% |
| 5 | -0.33 | 0.95 | -0.84% | 3.00% | 23.8% |
| 10 | 0.25 | 1.18 | 0.60% | 1.96% | 15.6% |
| 20 | 0.80 | 1.52 | 1.78% | 1.35% | 10.7% |
| 40 | 1.06 | 1.63 | 2.33% | 0.99% | 7.8% |
| 60 | 1.28 | 1.78 | 2.84% | 0.85% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | -0.36 | -0.07 | 0.06 | -0.03 | 0.41 | 0.26 | -0.26 | 0.36 | 0.15 | 0.04 | -0.44 | -0.02 | 0.98 | 0.16 | -0.32 | -0.19 | 1.00 | 0.37 | 0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.17 | 2.14 | 1.65 | -0.67 | -4.77 | 2.14 | 1.65 |
| 2023 | 0.76 | 1.41 | 0.90 | 1.50 | -3.28 | 1.41 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.78

- Top 1% of name-days: 27% of the gross P&L (14% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 2.11 (return a year 4.33% against 3.94%).
- Against the market: long side 2.10% a year (Sharpe 1.17), short side 1.88% (Sharpe 1.37; positive = its names lagged the market); long share 53%. Raw: long 2.98%, short 0.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.78% | 0.65 | 0.34 |
| mid | 64% | 2.53% | 1.98 | 0.34 |
| high | 16% | 0.62% | 0.53 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.212% | 5.4% | 439 |
| SNTA@2007-02-06 | MDGL | 0.210% | 5.3% | 501 |
| FRC@2010-12-09 |  | -0.208% | -5.3% | 333 |
| VTYX@2021-10-21 | VTYX | -0.189% | -4.8% | 230 |
| CVNA@2017-04-28 | CVNA | -0.184% | -4.7% | 481 |
| SI@2019-11-07 | SI | -0.176% | -4.5% | 314 |
| KOD@2018-10-04 | KOD | -0.155% | -3.9% | 40 |
| VRM@2020-06-09 | VRM | -0.146% | -3.7% | 63 |
| VRX@2004-01-02 | BHC | -0.144% | -3.7% | 478 |
| PRVB@2018-07-24 |  | -0.132% | -3.4% | 81 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00130 | 268.1% | 0.3476% | 4.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00174 | 198.9% | 0.3467% | 4.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00120 | 259.7% | -0.3117% | -4.0% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00390 | -61.5% | -0.2394% | -3.1% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00275 | -80.4% | -0.2213% | -2.8% | yes |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00272 | -80.6% | -0.2194% | -2.8% | yes |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00305 | 57.7% | 0.1758% | 2.2% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00245 | -67.2% | -0.1644% | -2.1% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | 0.00306 | 49.2% | 0.1507% | 1.9% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00149 | 99.7% | -0.1482% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: -15% of the gross P&L (34% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 2.22% against 1.18%).
- Against the market: long side 1.21% a year (Sharpe 0.28), short side -0.04% (Sharpe -0.02; positive = its names lagged the market); long share 103%. Raw: long 2.15%, short -0.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 0.89% | 0.41 | 0.36 |
| mid | -2% | -0.03% | -0.01 | 0.34 |
| high | 27% | 0.31% | 0.18 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FATE@2013-10-01 | FATE | -0.369% | -31.2% | 376 |
| TENB@2018-07-26 | TENB | -0.366% | -31.0% | 501 |
| RDYN@2006-06-28 |  | 0.355% | 30.0% | 332 |
| CTLT@2014-07-31 | CTLT | -0.350% | -29.6% | 501 |
| EBIX@2004-01-02 | EBIX | 0.249% | 21.1% | 482 |
| INDO@2019-12-19 | INDO | -0.246% | -20.9% | 169 |
| CTRN@2005-05-18 | CTRN | 0.245% | 20.7% | 385 |
| TBRG@2018-07-17 | RPAY | 0.243% | 20.6% | 501 |
| DCPH@2017-09-28 | DCPH | 0.241% | 20.4% | 501 |
| SGFY@2021-02-11 |  | 0.222% | 18.8% | 228 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00925 | -61.5% | -0.5685% | -24.2% |  |
| 2023-02-09 | RDYN@2006-06-28 | CSII | 0.01146 | 48.4% | 0.5546% | 23.6% |  |
| 2022-08-22 | SGFY@2021-02-11 | SGFY | 0.01573 | 32.1% | 0.5047% | 21.5% |  |
| 2023-08-22 | FN@2010-06-25 | FN | 0.01390 | 31.6% | 0.4390% | 18.7% |  |
| 2023-06-27 | XPOF@2021-07-23 | XPOF | 0.01126 | -37.4% | -0.4209% | -17.9% |  |
| 2022-11-29 | CTRN@2005-05-18 | CTRN | 0.01476 | 27.5% | 0.4052% | 17.3% |  |
| 2022-11-28 | PLL@2020-09-28 | PLL | 0.08959 | -4.4% | -0.3915% | -16.7% |  |
| 2023-11-27 | VCTR@2018-02-08 | VCTR | 0.13406 | -2.9% | -0.3908% | -16.6% |  |
| 2022-06-07 | MRTX@2013-07-15 | MRTX | 0.01050 | 36.4% | 0.3826% | 16.3% |  |
| 2023-03-21 | HAQ.U@2005-07-29 | ALT | 0.00677 | -54.7% | -0.3700% | -15.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.44 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **3,438**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
