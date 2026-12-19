# r2_al32_trial_ph3_start__z

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + n), held 63 sessions, z-scored (the weight, not only the order, counts).

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.59 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.65 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 183% / 18% / 139% |
| rank IC (1 session ahead), mean | 0.0088 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 3.30 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0047 / -0.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 2.99% |
| daily turnover | 3.6% |
| cost-model cost a year | 2.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.18% / -0.47% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.56 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.40 | 0.41 |
| residual Sharpe after momentum and reversal | 0.59 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.66 |
| rank IC x 100 | 0.88 | 1.14 |
| IC t-stat | 3.30 | 3.71 |
| P&L t-stat, gross, unsmoothed | 1.26 | 1.28 |
| Sharpe, gross, best-net half-life | 0.57 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.47 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.59** | 0.04 | -0.06 | 0.00 |
| unsmoothed (h0) | 0.40 | 0.43 | 0.04 | -0.09 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.00 | 0.01 | 0.02 | 0.01 | 0.04 | 0.02 | 0.09 | 0.06 | -0.01 | -0.07 | -0.06 | 0.00 | -0.07 | 0.04 | 0.02 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.24 | 0.40 | 1.82% | 0.94% | 7.5% |
| 2 | 0.24 | 0.37 | 1.79% | 0.71% | 5.6% |
| 5 | 0.24 | 0.36 | 1.79% | 0.62% | 4.9% |
| 10 | 0.30 | 0.41 | 2.12% | 0.57% | 4.5% |
| 20 | 0.38 | 0.49 | 2.61% | 0.52% | 4.1% |
| 40 | 0.43 | 0.54 | 2.84% | 0.48% | 3.8% |
| 60 | 0.46 | 0.57 | 2.99% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.88 | 0.89 | 0.89 | 0.91 | 0.92 | 0.82 | 0.82 | 0.76 | 0.77 | 0.79 | 0.70 | 0.67 | 0.73 | 0.68 | 0.71 | 0.73 | 0.73 | 0.67 | 0.72 | 0.77 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.37 | 0.53 | 0.43 | 1.15 | 0.96 | 0.53 | 0.43 |
| 2013 | 1.28 | 1.27 | 1.16 | 1.79 | 1.61 | 1.27 | 1.16 |
| 2014 | 0.08 | -0.07 | -0.17 | 0.40 | 0.24 | -0.07 | -0.17 |
| 2015 | 0.42 | 2.07 | 1.96 | 0.80 | 0.61 | 2.07 | 1.96 |
| 2016 | 1.20 | -0.82 | -0.96 | -1.45 | -1.63 | -0.82 | -0.96 |
| 2017 | 0.30 | -1.12 | -1.24 | -0.72 | -0.88 | -1.12 | -1.24 |
| 2018 | 0.77 | 1.93 | 1.81 | 0.35 | 0.19 | 1.93 | 1.81 |
| 2019 | 1.32 | 0.90 | 0.78 | 0.79 | 0.66 | 0.90 | 0.78 |
| 2020 | 0.59 | -0.33 | -0.43 | 0.03 | -0.12 | -0.33 | -0.43 |
| 2021 | 1.48 | 1.25 | 1.15 | 0.89 | 0.76 | 1.25 | 1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: 183% of the gross P&L (18% of the absolute contributions); top 10 names: 139%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 3.73% against 3.69%).
- Against the market: long side 4.18% a year (Sharpe 0.40), short side -0.47% (Sharpe -0.05; positive = its names lagged the market); long share 113%. Raw: long 12.02%, short -8.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 1.09% | 0.24 | 0.30 |
| mid | 24% | 0.87% | 0.20 | 0.35 |
| high | 47% | 1.73% | 0.55 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.821% | 22.2% | 695 |
| PCYC@2004-01-02 |  | 0.673% | 18.2% | 857 |
| BTAI@2018-03-08 | BTAI | 0.634% | 17.2% | 442 |
| INSY@2013-05-02 | INSY | 0.515% | 13.9% | 1176 |
| RARE@2014-01-31 | RARE | 0.462% | 12.5% | 1742 |
| ESPR@2013-06-26 | ESPR | 0.458% | 12.4% | 1762 |
| WPI@2004-01-02 |  | 0.448% | 12.1% | 2116 |
| ARIA@2004-01-02 |  | 0.396% | 10.7% | 1257 |
| MRNA@2018-12-07 | MRNA | 0.357% | 9.7% | 525 |
| CLVS@2011-11-16 | CLVS | 0.356% | 9.6% | 1913 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.01498 | 230.9% | 3.4601% | 9.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.03805 | 86.9% | 3.3049% | 9.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.03313 | 97.6% | 3.2344% | 8.8% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.04196 | 70.5% | 2.9606% | 8.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00849 | 295.4% | -2.5076% | -6.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01131 | 199.7% | -2.2586% | -6.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02438 | 74.1% | 1.8077% | 4.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00626 | 281.1% | -1.7596% | -4.8% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.02709 | -63.6% | -1.7229% | -4.7% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.02553 | 64.9% | 1.6558% | 4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 229% of the gross P&L (23% of the absolute contributions); top 10 names: 157%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 4.06% against 3.01%).
- Against the market: long side 3.43% a year (Sharpe 0.31), short side -0.42% (Sharpe -0.05; positive = its names lagged the market); long share 114%. Raw: long 11.28%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.75% | 0.15 | 0.29 |
| mid | 22% | 0.66% | 0.12 | 0.34 |
| high | 53% | 1.60% | 0.43 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.944% | 31.3% | 857 |
| ESPR@2013-06-26 | ESPR | 0.743% | 24.7% | 1762 |
| AKBA@2014-03-20 | AKBA | 0.565% | 18.7% | 168 |
| RDUS@2014-06-06 | RDUS | -0.543% | -18.0% | 1660 |
| ISIS@2004-01-02 | IONS | 0.542% | 18.0% | 2517 |
| RARX@2016-10-26 |  | 0.530% | 17.6% | 274 |
| BTAI@2018-03-08 | BTAI | 0.513% | 17.0% | 442 |
| WPI@2004-01-02 |  | 0.492% | 16.3% | 2116 |
| RARE@2014-01-31 | RARE | 0.479% | 15.9% | 1742 |
| INSY@2013-05-02 | INSY | 0.459% | 15.2% | 1176 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.05311 | 101.1% | 5.3692% | 17.8% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.08399 | 40.9% | 3.4339% | 11.4% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.04289 | -75.5% | -3.2380% | -10.8% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.04032 | 61.9% | 2.4960% | 8.3% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.03885 | -63.6% | -2.4701% | -8.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00762 | 295.4% | -2.2526% | -7.5% |  |
| 2020-05-05 | AKBA@2014-03-20 | AKBA | 0.05570 | 38.0% | 2.1161% | 7.0% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.03970 | 49.0% | 1.9437% | 6.5% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.02690 | -71.0% | -1.9099% | -6.3% |  |
| 2014-10-27 | AVII@2004-01-02 | SRPT | 0.05692 | -32.5% | -1.8482% | -6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.95 | 0.83 | 0.68 |

## Trials

Trials in this window, every evaluation counted: **79,473**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
