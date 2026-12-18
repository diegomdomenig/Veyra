# r2_al32_trial_ph3_start__unw

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 (unweighted), held 63 sessions.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.66 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.72 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 152% / 13% / 149% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0020 / -0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 1.89% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.59% / -0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.58.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.16 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.41 | 0.10 |
| residual Sharpe after momentum and reversal | 0.66 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.35 |
| rank IC x 100 | 0.20 | 1.14 |
| IC t-stat | 1.20 | 3.51 |
| P&L t-stat, gross, unsmoothed | 1.28 | 0.32 |
| Sharpe, gross, best-net half-life | 0.58 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.58 | **0.66** | -0.06 | -0.08 | 0.01 |
| unsmoothed (h0) | 0.41 | 0.49 | -0.09 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.05 | -0.06 | -0.05 | 0.12 | -0.04 | -0.07 | 0.11 | -0.03 | -0.02 | -0.04 | -0.02 | 0.05 | -0.03 | -0.02 | 0.04 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.41 | 1.01% | 0.64% | 5.1% |
| 2 | 0.23 | 0.39 | 1.08% | 0.50% | 4.0% |
| 5 | 0.24 | 0.39 | 1.08% | 0.45% | 3.6% |
| 10 | 0.28 | 0.43 | 1.26% | 0.42% | 3.3% |
| 20 | 0.36 | 0.50 | 1.59% | 0.39% | 3.1% |
| 40 | 0.41 | 0.55 | 1.77% | 0.36% | 2.9% |
| 60 | 0.44 | 0.58 | 1.89% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.23 | 0.21 | 0.21 | 0.24 | 0.20 | 0.18 | 0.13 | 0.14 | 0.15 | 0.10 | 0.06 | 0.08 | 0.05 | 0.05 | 0.07 | 0.08 | 0.05 | 0.07 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 0.67 | 0.52 | 0.94 | 0.71 | 0.67 | 0.52 |
| 2013 | 0.50 | 0.99 | 0.85 | 1.01 | 0.81 | 0.99 | 0.85 |
| 2014 | -0.15 | -0.06 | -0.19 | 0.22 | 0.03 | -0.06 | -0.19 |
| 2015 | -0.46 | 1.46 | 1.29 | 0.04 | -0.21 | 1.46 | 1.29 |
| 2016 | 0.56 | -0.50 | -0.66 | -1.19 | -1.39 | -0.50 | -0.66 |
| 2017 | -0.44 | -0.48 | -0.63 | -0.53 | -0.71 | -0.48 | -0.63 |
| 2018 | 0.61 | 2.34 | 2.19 | 1.24 | 1.04 | 2.34 | 2.19 |
| 2019 | 0.82 | 1.26 | 1.12 | 1.66 | 1.48 | 1.26 | 1.12 |
| 2020 | -0.32 | -0.83 | -0.95 | -0.46 | -0.64 | -0.83 | -0.95 |
| 2021 | 0.53 | 1.25 | 1.13 | 1.08 | 0.92 | 1.25 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.58

- Top 1% of name-days: 152% of the gross P&L (13% of the absolute contributions); top 10 names: 149%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.79% against 2.49%).
- Against the market: long side 2.59% a year (Sharpe 0.35), short side -0.10% (Sharpe -0.01; positive = its names lagged the market); long share 104%. Raw: long 10.46%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.44% | 0.48 | 0.21 |
| mid | 10% | 0.25% | 0.09 | 0.25 |
| high | 32% | 0.80% | 0.29 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.634% | 25.5% | 695 |
| LLY@2004-01-02 | LLY | 0.490% | 19.7% | 2517 |
| GILD@2004-01-02 | GILD | 0.428% | 17.2% | 2517 |
| AMGN@2004-01-02 | AMGN | 0.331% | 13.3% | 2517 |
| ABBVw@2012-12-10 | ABBV | 0.319% | 12.8% | 2035 |
| MED@2004-01-02 | MED | 0.313% | 12.6% | 1738 |
| BTAI@2018-03-08 | BTAI | 0.313% | 12.6% | 442 |
| PCYC@2004-01-02 |  | 0.310% | 12.4% | 857 |
| PFE@2004-01-02 | PFE | 0.293% | 11.8% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.289% | 11.6% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00683 | 295.4% | -2.0175% | -8.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.02824 | 70.5% | 1.9924% | 8.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00801 | 230.9% | 1.8487% | 7.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.01591 | 86.9% | 1.3819% | 5.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00416 | 281.1% | -1.1701% | -4.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01475 | 74.1% | 1.0937% | 4.4% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.01674 | -63.6% | -1.0642% | -4.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00516 | 199.7% | -1.0304% | -4.1% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.02593 | 36.0% | 0.9341% | 3.8% |  |
| 2018-05-23 | CARA@2014-01-31 | CARA | 0.02110 | 42.8% | 0.9023% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: 224% of the gross P&L (15% of the absolute contributions); top 10 names: 152%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 2.63% against 1.91%).
- Against the market: long side 1.83% a year (Sharpe 0.23), short side 0.05% (Sharpe 0.01; positive = its names lagged the market); long share 97%. Raw: long 9.70%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 1.08% | 0.36 | 0.20 |
| mid | -1% | -0.02% | -0.01 | 0.26 |
| high | 44% | 0.84% | 0.29 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.466% | 24.5% | 1762 |
| AXSM@2015-11-19 | AXSM | 0.449% | 23.6% | 695 |
| PCYC@2004-01-02 |  | 0.411% | 21.6% | 857 |
| LLY@2004-01-02 | LLY | 0.379% | 19.9% | 2517 |
| VNDA@2006-04-12 | VNDA | 0.341% | 17.9% | 2098 |
| ABBVw@2012-12-10 | ABBV | 0.308% | 16.1% | 2035 |
| REGN@2004-01-02 | REGN | 0.289% | 15.2% | 2517 |
| MYL@2004-01-02 |  | -0.273% | -14.3% | 2244 |
| GILD@2004-01-02 | GILD | 0.270% | 14.2% | 2517 |
| AKBA@2014-03-20 | AKBA | 0.255% | 13.4% | 168 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.02032 | 101.1% | 2.0542% | 10.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00684 | 295.4% | -2.0219% | -10.6% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.02779 | -63.6% | -1.7671% | -9.3% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.02376 | 61.9% | 1.4709% | 7.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.02078 | 70.5% | 1.4663% | 7.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01930 | 74.1% | 1.4311% | 7.5% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.02187 | 63.2% | 1.3827% | 7.3% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.01906 | -71.0% | -1.3535% | -7.1% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.01768 | -75.5% | -1.3346% | -7.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.01333 | -89.9% | -1.1983% | -6.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.54 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **33,686**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
