# r2_al32_trial_ph3_start__few2

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; only companies with at most 2 Phase 3 trials known in the previous 756 sessions, x = 1 / (1 + n), held 63 sessions.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.29 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.30 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 367% / 23% / 284% |
| rank IC (1 session ahead), mean | 0.0109 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 3.01 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0129 / 1.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.27 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 1.70% |
| daily turnover | 4.1% |
| cost-model cost a year | 3.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.10% / -1.60% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 8% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.36 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.08 | 0.08 |
| residual Sharpe after momentum and reversal | 0.29 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.32 |
| rank IC x 100 | 1.09 | 0.84 |
| IC t-stat | 3.01 | 2.57 |
| P&L t-stat, gross, unsmoothed | 0.27 | 0.26 |
| Sharpe, gross, best-net half-life | 0.30 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.29 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.30 | **0.29** | 0.11 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.08 | 0.06 | 0.13 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.01 | 0.03 | 0.01 | 0.01 | 0.06 | 0.07 | 0.05 | 0.10 | -0.01 | -0.07 | -0.05 | -0.02 | -0.07 | 0.04 | 0.02 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.08 | -0.45% | 0.97% | 7.7% |
| 2 | 0.04 | 0.15 | 0.31% | 0.78% | 6.2% |
| 5 | 0.13 | 0.24 | 1.18% | 0.69% | 5.5% |
| 10 | 0.06 | 0.15 | 0.49% | 0.62% | 4.9% |
| 20 | 0.11 | 0.21 | 0.94% | 0.56% | 4.5% |
| 40 | 0.21 | 0.30 | 1.70% | 0.52% | 4.1% |
| 60 | 0.19 | 0.29 | 1.47% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.09 | 1.12 | 1.17 | 1.26 | 1.27 | 1.19 | 1.24 | 1.11 | 1.19 | 1.18 | 1.04 | 1.02 | 1.00 | 0.84 | 0.84 | 0.84 | 0.84 | 0.77 | 0.78 | 0.89 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.81 | 0.66 | 0.57 | 0.61 | 0.43 | 0.66 | 0.57 |
| 2013 | -0.26 | 0.42 | 0.33 | 0.41 | 0.31 | 0.42 | 0.33 |
| 2014 | -0.09 | -0.21 | -0.29 | -0.08 | -0.19 | -0.21 | -0.29 |
| 2015 | 0.71 | 2.05 | 1.96 | 1.44 | 1.29 | 2.05 | 1.96 |
| 2016 | 2.04 | -0.37 | -0.50 | -0.85 | -1.00 | -0.37 | -0.50 |
| 2017 | 1.34 | -1.44 | -1.55 | -0.98 | -1.12 | -1.44 | -1.55 |
| 2018 | 0.45 | 1.25 | 1.13 | 0.26 | 0.12 | 1.25 | 1.13 |
| 2019 | 1.48 | -0.39 | -0.51 | -0.41 | -0.52 | -0.39 | -0.51 |
| 2020 | 0.76 | -0.31 | -0.40 | 0.35 | 0.22 | -0.31 | -0.40 |
| 2021 | 1.88 | 0.96 | 0.87 | 0.18 | 0.06 | 0.96 | 0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.30

- Top 1% of name-days: 367% of the gross P&L (23% of the absolute contributions); top 10 names: 284%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 2.16% against 2.46%).
- Against the market: long side 4.10% a year (Sharpe 0.34), short side -1.60% (Sharpe -0.17; positive = its names lagged the market); long share 164%. Raw: long 11.70%, short -9.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.51% | 0.09 | 0.34 |
| mid | 28% | 0.68% | 0.13 | 0.36 |
| high | 51% | 1.27% | 0.33 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 1.047% | 42.5% | 832 |
| ISIS@2004-01-02 | IONS | 0.900% | 36.6% | 2492 |
| BTAI@2018-03-08 | BTAI | 0.868% | 35.2% | 442 |
| INSY@2013-05-02 | INSY | 0.800% | 32.5% | 1166 |
| MRNA@2018-12-07 | MRNA | 0.756% | 30.7% | 525 |
| ITCI@2014-01-31 | ITCI | 0.584% | 23.7% | 1595 |
| RARE@2014-01-31 | RARE | 0.554% | 22.5% | 1742 |
| WPI@2004-01-02 |  | 0.550% | 22.3% | 2091 |
| AXSM@2015-11-19 | AXSM | 0.485% | 19.7% | 695 |
| ESPR@2013-06-26 | ESPR | 0.463% | 18.8% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.12869 | 40.9% | 5.2613% | 21.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.04911 | 97.6% | 4.7947% | 19.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.05069 | 86.9% | 4.4032% | 17.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.01589 | 230.9% | 3.6699% | 14.9% |  |
| 2013-10-30 | NUVA@2004-05-13 | NUVA | 0.14200 | 22.3% | 3.1710% | 12.9% |  |
| 2013-06-03 | SNTA@2007-02-06 | SNTA | 0.08256 | -34.0% | -2.8081% | -11.4% |  |
| 2021-07-19 | CYTK@2004-04-29 | CYTK | 0.06733 | 40.4% | 2.7204% | 11.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01249 | 199.7% | -2.4938% | -10.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.03599 | 64.9% | 2.3346% | 9.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02875 | 74.1% | 2.1315% | 8.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: 745% of the gross P&L (30% of the absolute contributions); top 10 names: 478%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 1.70% against 0.74%).
- Against the market: long side 1.81% a year (Sharpe 0.15), short side -1.03% (Sharpe -0.11; positive = its names lagged the market); long share 232%. Raw: long 8.63%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 0.49% | 0.08 | 0.31 |
| mid | 60% | 0.44% | 0.07 | 0.33 |
| high | -27% | -0.20% | -0.05 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ISIS@2004-01-02 | IONS | 1.065% | 144.8% | 2247 |
| RARE@2014-01-31 | RARE | 0.959% | 130.3% | 1716 |
| AKBA@2014-03-20 | AKBA | 0.818% | 111.2% | 168 |
| INSY@2013-05-02 | INSY | 0.776% | 105.5% | 1151 |
| SNTA@2007-02-06 | MDGL | -0.765% | -104.0% | 1182 |
| RDUS@2014-06-06 | RDUS | -0.757% | -102.8% | 1634 |
| RARX@2016-10-26 |  | 0.717% | 97.5% | 274 |
| BTAI@2018-03-08 | BTAI | 0.716% | 97.3% | 431 |
| MGNX@2013-10-10 | MGNX | -0.715% | -97.2% | 1716 |
| PCYC@2004-01-02 |  | 0.700% | 95.1% | 613 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.07039 | 101.1% | 7.1163% | 96.8% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.12049 | 40.9% | 4.9264% | 67.0% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.05131 | -75.5% | -3.8741% | -52.7% |  |
| 2020-05-05 | AKBA@2014-03-20 | AKBA | 0.07833 | 38.0% | 2.9759% | 40.5% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.04495 | 64.9% | 2.9159% | 39.7% |  |
| 2021-07-19 | CYTK@2004-04-29 | CYTK | 0.06814 | 40.4% | 2.7531% | 37.5% |  |
| 2020-03-17 | EPZM@2013-05-31 | EPZM | 0.12222 | 20.6% | 2.5137% | 34.2% |  |
| 2013-05-07 | SNTA@2007-02-06 | SNTA | 0.15824 | -15.5% | -2.4488% | -33.3% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | 0.05333 | -44.3% | -2.3625% | -32.1% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.04795 | 49.0% | 2.3475% | 31.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.41 | 0.81 | 0.75 |

## Trials

Trials in this window, every evaluation counted: **35,016**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
