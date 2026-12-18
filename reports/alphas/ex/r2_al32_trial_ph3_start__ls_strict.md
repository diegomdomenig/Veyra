# r2_al32_trial_ph3_start__ls_strict

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; sponsors matched by exact name only (catalogue D7), x = 1 / (1 + n), held 63 sessions; control group: E_drug names with a Phase 3 registration in the trailing 1,008 sessions only.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.30 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.37 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 249% / 17% / 138% |
| rank IC (1 session ahead), mean | 0.0110 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 3.03 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 1.82% |
| daily turnover | 4.6% |
| cost-model cost a year | 5.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.46% / 0.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.22 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.14 | 0.06 |
| residual Sharpe after momentum and reversal | 0.30 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.23 |
| rank IC x 100 | 1.10 | 0.18 |
| IC t-stat | 3.03 | 0.63 |
| P&L t-stat, gross, unsmoothed | 0.46 | 0.21 |
| Sharpe, gross, best-net half-life | 0.29 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.15 |
| best-net half-life | 20 | 20 |
| style R² | 0.02 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.29 | **0.30** | 0.17 | -0.11 | 0.01 |
| unsmoothed (h0) | 0.14 | 0.16 | 0.12 | -0.12 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | 0.06 | -0.04 | 0.02 | 0.05 | 0.09 | 0.06 | 0.07 | -0.02 | -0.04 | -0.05 | -0.01 | -0.07 | 0.02 | 0.02 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.14 | 0.24% | 0.86% | 6.8% |
| 2 | -0.01 | 0.09 | -0.07% | 0.69% | 5.5% |
| 5 | 0.02 | 0.11 | 0.15% | 0.64% | 5.1% |
| 10 | 0.07 | 0.16 | 0.68% | 0.60% | 4.8% |
| 20 | 0.20 | 0.29 | 1.82% | 0.58% | 4.6% |
| 40 | 0.20 | 0.29 | 1.70% | 0.56% | 4.5% |
| 60 | 0.03 | 0.12 | 0.24% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.10 | 1.04 | 1.06 | 1.14 | 1.17 | 1.15 | 1.24 | 1.14 | 1.10 | 1.12 | 1.05 | 1.04 | 1.03 | 1.01 | 0.97 | 0.97 | 0.96 | 0.97 | 0.97 | 1.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 3.57 | -0.43 | -0.52 | 0.57 | 0.45 | -0.43 | -0.52 |
| 2013 | 0.97 | 0.15 | 0.06 | -1.32 | -1.42 | 0.15 | 0.06 |
| 2014 | 0.52 | -0.14 | -0.23 | -0.03 | -0.13 | -0.14 | -0.23 |
| 2015 | 0.27 | 0.63 | 0.52 | -0.08 | -0.24 | 0.63 | 0.52 |
| 2016 | 0.93 | -0.67 | -0.76 | -1.18 | -1.31 | -0.67 | -0.76 |
| 2017 | 0.68 | -0.06 | -0.15 | 0.48 | 0.37 | -0.06 | -0.15 |
| 2018 | 1.69 | 1.21 | 1.10 | 0.69 | 0.54 | 1.21 | 1.10 |
| 2019 | 0.97 | 1.17 | 1.08 | 1.12 | 1.01 | 1.17 | 1.08 |
| 2020 | 0.55 | -0.36 | -0.46 | 0.06 | -0.06 | -0.36 | -0.46 |
| 2021 | 1.92 | 1.35 | 1.27 | 0.76 | 0.66 | 1.35 | 1.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.29

- Top 1% of name-days: 249% of the gross P&L (17% of the absolute contributions); top 10 names: 138%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 2.99% against 2.63%).
- Against the market: long side 2.46% a year (Sharpe 0.19), short side 0.16% (Sharpe 0.02; positive = its names lagged the market); long share 94%. Raw: long 9.36%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.44% | 0.07 | 0.37 |
| mid | 87% | 2.30% | 0.36 | 0.38 |
| high | -4% | -0.11% | -0.03 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ISIS@2004-01-02 | IONS | 1.177% | 44.7% | 2052 |
| AXSM@2015-11-19 | AXSM | 0.826% | 31.4% | 695 |
| SNTA@2007-02-06 | MDGL | -0.824% | -31.3% | 977 |
| PCYC@2004-01-02 |  | 0.823% | 31.3% | 634 |
| ESPR@2013-06-26 | ESPR | 0.792% | 30.1% | 1492 |
| OPK@2007-06-13 | OPK | 0.758% | 28.8% | 1234 |
| BTAI@2018-03-08 | BTAI | 0.679% | 25.8% | 442 |
| MGNX@2013-10-10 | MGNX | -0.655% | -24.9% | 1631 |
| RARE@2014-01-31 | RARE | 0.623% | 23.7% | 1742 |
| KPTI@2013-11-06 | KPTI | -0.577% | -21.9% | 1455 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.08266 | -63.6% | -5.2562% | -20.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.04919 | 101.1% | 4.9728% | 18.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01398 | 295.4% | -4.1315% | -15.7% |  |
| 2013-06-03 | SNTA@2007-02-06 | SNTA | 0.11808 | -34.0% | -4.0160% | -15.3% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.04338 | 70.5% | 3.0603% | 11.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.04053 | 74.1% | 3.0053% | 11.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.03428 | 86.9% | 2.9780% | 11.3% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.04345 | 63.2% | 2.7473% | 10.4% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.03863 | 64.9% | 2.5057% | 9.5% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.02929 | -75.5% | -2.2111% | -8.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: 313% of the gross P&L (18% of the absolute contributions); top 10 names: 220%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 2.60% against 1.32%).
- Against the market: long side 0.57% a year (Sharpe 0.04), short side 0.73% (Sharpe 0.07; positive = its names lagged the market); long share 44%. Raw: long 7.43%, short -6.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.14% | 0.02 | 0.34 |
| mid | 22% | 0.29% | 0.04 | 0.35 |
| high | 67% | 0.89% | 0.27 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 1.036% | 78.4% | 1455 |
| AXSM@2015-11-19 | AXSM | 0.843% | 63.8% | 695 |
| SNTA@2007-02-06 | MDGL | -0.776% | -58.8% | 874 |
| ITCI@2014-01-31 | ITCI | -0.769% | -58.2% | 1592 |
| MGNX@2013-10-10 | MGNX | -0.732% | -55.4% | 1588 |
| AKBA@2014-03-20 | AKBA | 0.720% | 54.5% | 168 |
| PCYC@2004-01-02 |  | 0.683% | 51.7% | 457 |
| ISIS@2004-01-02 | IONS | 0.644% | 48.7% | 1832 |
| RARE@2014-01-31 | RARE | 0.637% | 48.2% | 1739 |
| VNDA@2006-04-12 | VNDA | 0.619% | 46.8% | 1947 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.05235 | 101.1% | 5.2928% | 40.1% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.07920 | -63.6% | -5.0363% | -38.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01436 | 295.4% | -4.2418% | -32.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.05311 | 74.1% | 3.9381% | 29.8% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.04719 | -75.5% | -3.5631% | -27.0% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.04822 | 63.2% | 3.0494% | 23.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.04672 | 64.9% | 3.0305% | 23.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.04042 | 70.5% | 2.8518% | 21.6% |  |
| 2021-03-09 | ACAD@2004-05-27 | ACAD | 0.05801 | -45.3% | -2.6304% | -19.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.02886 | -89.9% | -2.5932% | -19.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **35,492**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
