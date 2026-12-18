# r2_al23_rec_event_surge__neg_z

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; surges only, x = min(-SURGE, 0); the value itself z-scored (the size of the surge sets the weight).

Family AL, catalogue idea AL23; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.82 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.82 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 143% / 17% / 145% |
| rank IC (1 session ahead), mean | 0.0161 |
| IC information ratio, annualised | 1.72 |
| IC t-stat (Newey-West, 10 lags) | 2.79 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.63 |
| Sharpe, net, traded one session later | 0.66 |
| Sharpe, net of the cost model ($100M) | 0.37 |
| annual return, net of 5 bps | 2.14% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.53% / 4.59% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.41 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.82 | 0.40 |
| residual Sharpe after momentum and reversal | 0.82 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.33 |
| rank IC x 100 | 1.61 | -0.07 |
| IC t-stat | 2.79 | -0.21 |
| P&L t-stat, gross, unsmoothed | 1.35 | 0.68 |
| Sharpe, gross, best-net half-life | 0.84 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 | 0.30 |
| best-net half-life | 2 | 2 |
| style R² | 0.07 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.84 | **0.82** | 0.09 | -0.04 | 0.02 |
| unsmoothed (h0) | 0.82 | 0.80 | 0.09 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.06 | 0.12 | -0.05 | 0.03 | -0.00 | 0.17 | 0.06 | 0.07 | -0.04 | -0.00 | -0.06 | -0.11 | -0.07 | 0.09 | 0.07 | 0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.59 | 0.82 | 2.03% | 0.53% | 4.2% |
| 2 | 0.63 | 0.84 | 2.14% | 0.47% | 3.7% |
| 5 | 0.59 | 0.79 | 2.01% | 0.43% | 3.5% |
| 10 | 0.40 | 0.59 | 1.36% | 0.41% | 3.2% |
| 20 | 0.18 | 0.36 | 0.60% | 0.38% | 3.0% |
| 40 | 0.06 | 0.24 | 0.20% | 0.35% | 2.8% |
| 60 | 0.07 | 0.24 | 0.22% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.61 | 1.66 | 1.61 | 1.66 | 1.61 | 1.58 | 1.61 | 1.54 | 1.51 | 1.57 | 1.51 | 1.46 | 1.45 | 1.37 | 1.38 | 1.43 | 1.39 | 1.36 | 1.41 | 1.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 2.20 | 0.77 | 0.56 | 1.03 | 0.81 | 0.77 | 0.56 |
| 2023 | 1.01 | 0.91 | 0.70 | 0.61 | 0.38 | 0.91 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.84

- Top 1% of name-days: 143% of the gross P&L (17% of the absolute contributions); top 10 names: 145%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.75% against 2.86%).
- Against the market: long side -1.53% a year (Sharpe -0.27), short side 4.59% (Sharpe 0.73; positive = its names lagged the market); long share -50%. Raw: long -0.67%, short 3.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.49% | 0.24 | 0.18 |
| mid | 48% | 1.36% | 0.69 | 0.24 |
| high | 35% | 1.01% | 0.43 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OM@2020-09-15 | OM | 0.899% | 31.4% | 147 |
| BAX@2004-01-02 | BAX | 0.847% | 29.6% | 501 |
| HYH@2014-11-03 | AVNS | 0.660% | 23.1% | 501 |
| BIO@2004-01-02 | BIO | 0.558% | 19.5% | 501 |
| ICUI@2004-01-02 | ICUI | 0.530% | 18.5% | 501 |
| OMCL@2004-01-02 | OMCL | 0.510% | 17.8% | 418 |
| QDEL@2004-01-02 | QDEL | 0.484% | 16.9% | 501 |
| VTRS@2020-11-17 | VTRS | 0.416% | 14.5% | 501 |
| APLS@2017-11-09 | APLS | -0.398% | -13.9% | 501 |
| GE@2004-01-02 | GE | -0.357% | -12.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-28 | VTRS@2020-11-17 | VTRS | -0.03645 | -24.3% | 0.8850% | 15.6% |  |
| 2023-10-13 | OM@2020-09-15 | OM | -0.01376 | -49.9% | 0.6871% | 12.1% |  |
| 2023-11-07 | ICUI@2004-01-02 | ICUI | -0.03089 | -17.3% | 0.5348% | 9.4% |  |
| 2022-11-03 | TNDM@2013-11-14 | TNDM | -0.01787 | -28.4% | 0.5071% | 8.9% |  |
| 2022-05-04 | RDYN@2006-06-28 | CSII | -0.03420 | -14.3% | 0.4877% | 8.6% |  |
| 2023-05-03 | HYH@2014-11-03 | AVNS | -0.03105 | -15.6% | 0.4846% | 8.5% |  |
| 2023-07-18 | MASI@2007-08-08 | MASI | -0.02363 | -20.0% | 0.4726% | 8.3% |  |
| 2022-11-03 | MLAB@2004-01-02 | MLAB | -0.03052 | 15.3% | -0.4659% | -8.2% |  |
| 2023-02-09 | BAX@2004-01-02 | BAX | -0.03554 | -12.1% | 0.4310% | 7.6% |  |
| 2022-05-18 | TGT@2004-01-02 | TGT | 0.01711 | -24.9% | -0.4264% | -7.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.82

- Top 1% of name-days: 153% of the gross P&L (18% of the absolute contributions); top 10 names: 148%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.70% against 2.81%).
- Against the market: long side -1.78% a year (Sharpe -0.31), short side 4.78% (Sharpe 0.76; positive = its names lagged the market); long share -59%. Raw: long -0.92%, short 3.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.12% | 0.06 | 0.18 |
| mid | 59% | 1.66% | 0.82 | 0.24 |
| high | 37% | 1.03% | 0.44 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAX@2004-01-02 | BAX | 0.869% | 30.9% | 501 |
| OM@2020-09-15 | OM | 0.838% | 29.8% | 147 |
| HYH@2014-11-03 | AVNS | 0.634% | 22.6% | 501 |
| BIO@2004-01-02 | BIO | 0.618% | 22.0% | 501 |
| ICUI@2004-01-02 | ICUI | 0.585% | 20.8% | 501 |
| OMCL@2004-01-02 | OMCL | 0.530% | 18.9% | 418 |
| QDEL@2004-01-02 | QDEL | 0.443% | 15.8% | 501 |
| ALGN@2004-01-02 | ALGN | -0.357% | -12.7% | 501 |
| SJM@2004-01-02 | SJM | -0.352% | -12.5% | 459 |
| DG@2009-11-13 | DG | 0.342% | 12.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-28 | VTRS@2020-11-17 | VTRS | -0.03650 | -24.3% | 0.8862% | 15.9% |  |
| 2022-11-03 | TNDM@2013-11-14 | TNDM | -0.02602 | -28.4% | 0.7384% | 13.2% |  |
| 2023-10-13 | OM@2020-09-15 | OM | -0.01399 | -49.9% | 0.6987% | 12.5% |  |
| 2023-11-07 | ICUI@2004-01-02 | ICUI | -0.03176 | -17.3% | 0.5499% | 9.9% |  |
| 2023-07-18 | MASI@2007-08-08 | MASI | -0.02455 | -20.0% | 0.4909% | 8.8% |  |
| 2022-11-03 | MLAB@2004-01-02 | MLAB | -0.03127 | 15.3% | -0.4774% | -8.6% |  |
| 2022-05-04 | RDYN@2006-06-28 | CSII | -0.03342 | -14.3% | 0.4764% | 8.5% |  |
| 2023-05-03 | HYH@2014-11-03 | AVNS | -0.02932 | -15.6% | 0.4576% | 8.2% |  |
| 2023-02-09 | BAX@2004-01-02 | BAX | -0.03513 | -12.1% | 0.4260% | 7.6% |  |
| 2022-05-18 | TGT@2004-01-02 | TGT | 0.01708 | -24.9% | -0.4259% | -7.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.25 | 1.71 | 1.17 |

## Trials

Trials in this window, every evaluation counted: **1,842**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
