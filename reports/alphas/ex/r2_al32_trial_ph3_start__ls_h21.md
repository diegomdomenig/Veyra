# r2_al32_trial_ph3_start__ls_h21

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + n), held 21 sessions; control group: E_drug names with a Phase 3 registration in the trailing 1,008 sessions only.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.65 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.61 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 133% / 15% / 61% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.88 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0032 / -0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.57 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 3.40% |
| daily turnover | 4.7% |
| cost-model cost a year | 3.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.05% / 1.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.60.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.25 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.17 | -0.12 |
| residual Sharpe after momentum and reversal | 0.65 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.36 |
| rank IC x 100 | -0.20 | 0.69 |
| IC t-stat | -0.88 | 2.15 |
| P&L t-stat, gross, unsmoothed | 0.57 | -0.37 |
| Sharpe, gross, best-net half-life | 0.63 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.17 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.63 | **0.65** | 0.03 | -0.08 | 0.00 |
| unsmoothed (h0) | 0.17 | 0.18 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | -0.03 | -0.06 | 0.09 | 0.00 | 0.01 | 0.04 | -0.01 | -0.01 | 0.01 | 0.00 | 0.02 | -0.02 | -0.06 | 0.02 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.17 | -0.72% | 1.71% | 13.6% |
| 2 | 0.08 | 0.29 | 0.57% | 1.19% | 9.5% |
| 5 | 0.16 | 0.34 | 1.12% | 0.98% | 7.8% |
| 10 | 0.25 | 0.41 | 1.70% | 0.82% | 6.5% |
| 20 | 0.38 | 0.52 | 2.51% | 0.68% | 5.4% |
| 40 | 0.50 | 0.63 | 3.40% | 0.59% | 4.7% |
| 60 | 0.48 | 0.60 | 3.33% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.20 | -0.14 | -0.18 | -0.17 | -0.11 | -0.07 | -0.13 | -0.20 | -0.24 | -0.32 | -0.35 | -0.33 | -0.39 | -0.35 | -0.43 | -0.40 | -0.45 | -0.52 | -0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 1.09 | 0.93 | 0.43 | 0.03 | 1.09 | 0.93 |
| 2013 | 0.18 | 0.75 | 0.60 | 1.62 | 1.29 | 0.75 | 0.60 |
| 2014 | -1.41 | -0.91 | -1.02 | -0.29 | -0.61 | -0.91 | -1.02 |
| 2015 | -1.13 | -0.15 | -0.32 | -1.53 | -1.88 | -0.15 | -0.32 |
| 2016 | 1.14 | 0.37 | 0.22 | -0.44 | -0.69 | 0.37 | 0.22 |
| 2017 | -1.38 | -1.08 | -1.22 | -0.98 | -1.26 | -1.08 | -1.22 |
| 2018 | 0.18 | 1.95 | 1.82 | 0.95 | 0.68 | 1.95 | 1.82 |
| 2019 | 1.14 | 1.79 | 1.71 | 1.21 | 0.99 | 1.79 | 1.71 |
| 2020 | -0.29 | 0.15 | 0.03 | 0.35 | 0.09 | 0.15 | 0.03 |
| 2021 | -0.73 | 1.71 | 1.59 | 0.04 | -0.19 | 1.71 | 1.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.63

- Top 1% of name-days: 133% of the gross P&L (15% of the absolute contributions); top 10 names: 61%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 3.62% against 4.24%).
- Against the market: long side 3.05% a year (Sharpe 0.32), short side 1.16% (Sharpe 0.14; positive = its names lagged the market); long share 72%. Raw: long 10.93%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.43% | 0.28 | 0.20 |
| mid | 44% | 1.85% | 0.43 | 0.26 |
| high | 23% | 0.96% | 0.26 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RARX@2016-10-26 |  | 0.780% | 18.4% | 143 |
| AXSM@2015-11-19 | AXSM | 0.754% | 17.8% | 695 |
| LLY@2004-01-02 | LLY | 0.593% | 14.0% | 2517 |
| GILD@2004-01-02 | GILD | 0.506% | 11.9% | 2517 |
| AVII@2004-01-02 | SRPT | -0.498% | -11.7% | 1824 |
| ESPR@2013-06-26 | ESPR | 0.489% | 11.5% | 1492 |
| PG@2004-01-02 | PG | -0.478% | -11.3% | 1503 |
| KPTI@2013-11-06 | KPTI | -0.459% | -10.8% | 1455 |
| PRTA@2012-12-21 | PRTA | 0.458% | 10.8% | 1200 |
| GTHX@2017-05-17 | GTHX | 0.437% | 10.3% | 294 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.07665 | 101.1% | 7.7498% | 18.3% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.04624 | 70.5% | 3.2620% | 7.7% |  |
| 2014-10-27 | AVII@2004-01-02 | SRPT | 0.09869 | -32.5% | -3.2045% | -7.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00734 | 295.4% | -2.1684% | -5.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02813 | 74.1% | 2.0858% | 4.9% |  |
| 2020-11-30 | GTHX@2017-05-17 | GTHX | 0.06931 | 27.7% | 1.9192% | 4.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00795 | 230.9% | 1.8364% | 4.3% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.02509 | -66.0% | 1.6557% | 3.9% |  |
| 2018-08-07 | ASTM@2004-01-02 | VCEL | 0.06572 | 25.0% | 1.6430% | 3.9% |  |
| 2019-04-16 | WVE@2015-11-11 | WVE | 0.05349 | -28.1% | -1.5015% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: 208% of the gross P&L (17% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 1.09% against 1.24%).
- Against the market: long side -0.32% a year (Sharpe -0.03), short side 1.52% (Sharpe 0.19; positive = its names lagged the market); long share -26%. Raw: long 7.55%, short -6.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 1.09% | 0.25 | 0.15 |
| mid | -14% | -0.17% | -0.04 | 0.22 |
| high | 26% | 0.32% | 0.07 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | -0.642% | -51.5% | 1664 |
| AXSM@2015-11-19 | AXSM | 0.509% | 40.9% | 695 |
| ABBVw@2012-12-10 | ABBV | 0.505% | 40.6% | 2035 |
| RARX@2016-10-26 |  | 0.496% | 39.9% | 143 |
| REGN@2004-01-02 | REGN | 0.476% | 38.2% | 2517 |
| TBPH@2014-06-03 | TBPH | -0.409% | -32.9% | 780 |
| JAZZ@2007-06-01 | JAZZ | -0.390% | -31.4% | 2517 |
| SGEN@2004-01-02 | SGEN | -0.381% | -30.6% | 2471 |
| VRX@2004-01-02 | BHC | -0.374% | -30.1% | 2517 |
| MDXG@2013-04-25 | MDXG | -0.374% | -30.0% | 885 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.04898 | 101.1% | 4.9518% | 39.8% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.05870 | 70.5% | 4.1415% | 33.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.04447 | -89.9% | -3.9964% | -32.2% | yes |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.05548 | 61.9% | 3.4345% | 27.6% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.04671 | -71.0% | -3.3170% | -26.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.03941 | 74.1% | 2.9218% | 23.5% |  |
| 2021-07-19 | CYTK@2004-04-29 | CYTK | 0.05885 | 40.4% | 2.3779% | 19.1% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | 0.06034 | 38.3% | 2.3134% | 18.6% |  |
| 2018-02-20 | MDXG@2013-04-25 | MDXG | 0.05725 | -39.5% | -2.2632% | -18.2% |  |
| 2021-03-09 | ACAD@2004-05-27 | ACAD | 0.04391 | -45.3% | -1.9914% | -16.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **35,296**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
