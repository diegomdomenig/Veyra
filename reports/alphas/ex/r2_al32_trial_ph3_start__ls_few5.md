# r2_al32_trial_ph3_start__ls_few5

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; only companies with at most 5 Phase 3 trials known in the previous 756 sessions, x = 1 / (1 + n), held 63 sessions; control group: E_drug names with a Phase 3 registration in the trailing 1,008 sessions only.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.61 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.62 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 159% / 15% / 84% |
| rank IC (1 session ahead), mean | 0.0087 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.89 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | 0.0076 / 1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.96 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.52 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 4.05% |
| daily turnover | 4.3% |
| cost-model cost a year | 3.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.28% / 0.57% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.60 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.31 | 0.31 |
| residual Sharpe after momentum and reversal | 0.61 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.54 |
| rank IC x 100 | 0.87 | 0.07 |
| IC t-stat | 2.89 | 0.26 |
| P&L t-stat, gross, unsmoothed | 0.96 | 0.98 |
| Sharpe, gross, best-net half-life | 0.62 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.52 |
| best-net half-life | 40 | 40 |
| style R² | 0.03 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.62 | **0.61** | 0.18 | -0.08 | 0.01 |
| unsmoothed (h0) | 0.31 | 0.30 | 0.17 | -0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | 0.06 | 0.01 | -0.03 | 0.06 | 0.11 | 0.06 | 0.10 | -0.03 | -0.05 | -0.06 | -0.02 | -0.07 | 0.04 | 0.03 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.31 | 1.41% | 0.96% | 7.6% |
| 2 | 0.20 | 0.32 | 1.74% | 0.76% | 6.0% |
| 5 | 0.19 | 0.29 | 1.61% | 0.68% | 5.4% |
| 10 | 0.30 | 0.40 | 2.56% | 0.63% | 5.0% |
| 20 | 0.40 | 0.50 | 3.26% | 0.58% | 4.6% |
| 40 | 0.52 | 0.62 | 4.05% | 0.54% | 4.3% |
| 60 | 0.48 | 0.58 | 3.73% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.87 | 0.80 | 0.91 | 0.91 | 0.88 | 0.78 | 0.83 | 0.76 | 0.86 | 0.85 | 0.70 | 0.79 | 0.75 | 0.69 | 0.65 | 0.64 | 0.63 | 0.61 | 0.56 | 0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.56 | 0.99 | 0.87 | 0.49 | 0.31 | 0.99 | 0.87 |
| 2013 | 0.87 | 0.63 | 0.52 | 0.84 | 0.68 | 0.63 | 0.52 |
| 2014 | -0.24 | -0.66 | -0.76 | -0.08 | -0.21 | -0.66 | -0.76 |
| 2015 | 0.97 | 1.74 | 1.63 | 0.73 | 0.56 | 1.74 | 1.63 |
| 2016 | 0.94 | -0.51 | -0.61 | -1.14 | -1.27 | -0.51 | -0.61 |
| 2017 | -0.38 | -0.67 | -0.77 | -0.24 | -0.38 | -0.67 | -0.77 |
| 2018 | 1.40 | 1.85 | 1.74 | 1.14 | 0.98 | 1.85 | 1.74 |
| 2019 | 0.79 | 1.25 | 1.17 | 0.86 | 0.74 | 1.25 | 1.17 |
| 2020 | 0.96 | -0.15 | -0.24 | -0.34 | -0.47 | -0.15 | -0.24 |
| 2021 | 0.69 | 2.03 | 1.94 | 1.23 | 1.10 | 2.03 | 1.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.62

- Top 1% of name-days: 159% of the gross P&L (15% of the absolute contributions); top 10 names: 84%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 4.35% against 4.84%).
- Against the market: long side 4.28% a year (Sharpe 0.37), short side 0.57% (Sharpe 0.06; positive = its names lagged the market); long share 88%. Raw: long 12.13%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.98% | 0.18 | 0.31 |
| mid | 59% | 2.87% | 0.52 | 0.37 |
| high | 21% | 0.99% | 0.29 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.830% | 17.2% | 857 |
| AXSM@2015-11-19 | AXSM | 0.720% | 14.9% | 695 |
| ISIS@2004-01-02 | IONS | 0.666% | 13.8% | 2219 |
| WPI@2004-01-02 |  | 0.644% | 13.3% | 2116 |
| BTAI@2018-03-08 | BTAI | 0.641% | 13.3% | 442 |
| MRNA@2018-12-07 | MRNA | 0.591% | 12.2% | 370 |
| KPTI@2013-11-06 | KPTI | -0.544% | -11.2% | 1455 |
| AVII@2004-01-02 | SRPT | -0.539% | -11.1% | 1824 |
| RARX@2016-10-26 |  | 0.531% | 11.0% | 143 |
| INSY@2013-05-02 | INSY | 0.501% | 10.4% | 1166 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.05161 | 101.1% | 5.2183% | 10.8% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.07840 | 40.9% | 3.2053% | 6.6% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.04337 | 70.5% | 3.0595% | 6.3% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.04505 | -63.6% | -2.8646% | -5.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.02698 | 97.6% | 2.6345% | 5.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00835 | 295.4% | -2.4661% | -5.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.02755 | 86.9% | 2.3933% | 5.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.01093 | 193.5% | -2.1152% | -4.4% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.03235 | 64.4% | -2.0824% | -4.3% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.05776 | 36.0% | 2.0810% | 4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: 257% of the gross P&L (17% of the absolute contributions); top 10 names: 109%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 3.80% against 2.62%).
- Against the market: long side 3.51% a year (Sharpe 0.29), short side -0.89% (Sharpe -0.09; positive = its names lagged the market); long share 134%. Raw: long 11.58%, short -8.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.61% | 0.11 | 0.31 |
| mid | 35% | 0.93% | 0.15 | 0.36 |
| high | 41% | 1.08% | 0.27 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 1.023% | 39.1% | 750 |
| AXSM@2015-11-19 | AXSM | 0.886% | 33.9% | 695 |
| ITCI@2014-01-31 | ITCI | -0.749% | -28.6% | 1595 |
| SNTA@2007-02-06 | MDGL | -0.701% | -26.8% | 1008 |
| WPI@2004-01-02 |  | 0.682% | 26.1% | 2083 |
| AKBA@2014-03-20 | AKBA | 0.632% | 24.1% | 168 |
| OPK@2007-06-13 | OPK | 0.584% | 22.3% | 1288 |
| MGNX@2013-10-10 | MGNX | -0.576% | -22.0% | 1591 |
| RARE@2014-01-31 | RARE | 0.539% | 20.6% | 1742 |
| ESPR@2013-06-26 | ESPR | 0.527% | 20.1% | 1458 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.04993 | 101.1% | 5.0479% | 19.3% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.06931 | -63.6% | -4.4072% | -16.9% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.08102 | 40.9% | 3.3126% | 12.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.04441 | 70.5% | 3.1329% | 12.0% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.03861 | -75.5% | -2.9149% | -11.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00962 | 295.4% | -2.8426% | -10.9% |  |
| 2014-01-30 | ALXN@2004-01-02 | ALXN | 0.11792 | 21.1% | 2.4927% | 9.5% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.03504 | 64.9% | 2.2727% | 8.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02989 | 74.1% | 2.2162% | 8.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00954 | 230.9% | -2.2026% | -8.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **78,752**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
