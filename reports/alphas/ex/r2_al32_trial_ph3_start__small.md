# r2_al32_trial_ph3_start__small

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + n), held 63 sessions; E_drug names at or below the E_drug median of 63-session dollar volume at t-1 only.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.22 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.35 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 320% / 17% / 213% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.46 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0117 / -0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.58 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 1.29% |
| daily turnover | 4.6% |
| cost-model cost a year | 4.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.20% / -1.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.19 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.18 | 0.19 |
| residual Sharpe after momentum and reversal | 0.22 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.45 |
| rank IC x 100 | 0.40 | 0.97 |
| IC t-stat | 1.46 | 2.94 |
| P&L t-stat, gross, unsmoothed | 0.58 | 0.60 |
| Sharpe, gross, best-net half-life | 0.25 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.09 |
| best-net half-life | 40 | 10 |
| style R² | 0.02 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.25 | **0.22** | 0.10 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.18 | 0.17 | 0.07 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.01 | 0.01 | -0.02 | 0.02 | 0.06 | 0.05 | 0.00 | 0.06 | -0.03 | -0.06 | -0.05 | 0.00 | -0.07 | 0.03 | 0.02 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.18 | 0.46% | 1.20% | 9.5% |
| 2 | -0.03 | 0.08 | -0.32% | 0.92% | 7.3% |
| 5 | -0.09 | 0.01 | -0.90% | 0.81% | 6.4% |
| 10 | 0.06 | 0.16 | 0.58% | 0.74% | 5.8% |
| 20 | 0.12 | 0.22 | 1.10% | 0.66% | 5.2% |
| 40 | 0.15 | 0.25 | 1.29% | 0.58% | 4.6% |
| 60 | 0.13 | 0.22 | 1.05% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.26 | 0.29 | 0.39 | 0.40 | 0.38 | 0.30 | 0.24 | 0.26 | 0.33 | 0.28 | 0.37 | 0.36 | 0.35 | 0.31 | 0.15 | 0.12 | 0.22 | 0.24 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | -0.11 | -0.21 | -0.05 | -0.23 | -0.11 | -0.21 |
| 2013 | -0.27 | 0.10 | 0.01 | 0.05 | -0.08 | 0.10 | 0.01 |
| 2014 | -0.66 | -0.61 | -0.71 | -0.69 | -0.80 | -0.61 | -0.71 |
| 2015 | 0.25 | 1.43 | 1.33 | 0.35 | 0.17 | 1.43 | 1.33 |
| 2016 | 0.63 | -0.27 | -0.38 | -0.97 | -1.11 | -0.27 | -0.38 |
| 2017 | 1.58 | -0.18 | -0.28 | 0.79 | 0.67 | -0.18 | -0.28 |
| 2018 | -0.13 | 0.35 | 0.24 | -0.36 | -0.53 | 0.35 | 0.24 |
| 2019 | 0.78 | 1.66 | 1.57 | 1.29 | 1.18 | 1.66 | 1.57 |
| 2020 | -0.42 | -0.81 | -0.89 | 0.40 | 0.26 | -0.81 | -0.89 |
| 2021 | 1.36 | 1.30 | 1.20 | 0.65 | 0.52 | 1.30 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.25

- Top 1% of name-days: 320% of the gross P&L (17% of the absolute contributions); top 10 names: 213%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 2.72% against 2.12%).
- Against the market: long side 3.20% a year (Sharpe 0.25), short side -1.07% (Sharpe -0.10; positive = its names lagged the market); long share 150%. Raw: long 11.07%, short -8.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.45% | 0.07 | 0.46 |
| mid | 135% | 2.86% | 0.45 | 0.47 |
| high | -56% | -1.20% | -0.45 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 1.212% | 57.1% | 575 |
| BTAI@2018-03-08 | BTAI | 0.818% | 38.6% | 442 |
| TGTX@2013-05-30 | TGTX | 0.663% | 31.3% | 1438 |
| JAZZ@2007-06-01 | JAZZ | 0.643% | 30.3% | 431 |
| ESPR@2013-06-26 | ESPR | 0.579% | 27.3% | 1628 |
| PCRX@2011-02-03 | PCRX | 0.576% | 27.2% | 1936 |
| RARE@2014-01-31 | RARE | 0.572% | 27.0% | 1270 |
| SNTA@2007-02-06 | MDGL | -0.569% | -26.8% | 1216 |
| PCYC@2004-01-02 | PCYC | 0.553% | 26.1% | 373 |
| RDUS@2014-06-06 | RDUS | -0.519% | -24.5% | 1412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.07179 | 70.5% | 5.0647% | 23.9% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.04643 | 86.9% | 4.0331% | 19.0% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.05677 | -63.6% | -3.6098% | -17.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01790 | 199.7% | -3.5747% | -16.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.01518 | 230.9% | 3.5044% | 16.5% |  |
| 2013-06-03 | SNTA@2007-02-06 | SNTA | 0.08616 | -34.0% | -2.9303% | -13.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.01027 | 281.1% | -2.8855% | -13.6% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.04511 | 63.2% | 2.8526% | 13.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.03437 | 74.1% | 2.5485% | 12.0% |  |
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.08419 | -29.9% | -2.5157% | -11.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: 342% of the gross P&L (20% of the absolute contributions); top 10 names: 220%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 3.95% against 1.90%).
- Against the market: long side 2.79% a year (Sharpe 0.20), short side -0.92% (Sharpe -0.09; positive = its names lagged the market); long share 149%. Raw: long 10.55%, short -8.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.87% | 0.12 | 0.50 |
| mid | 59% | 1.13% | 0.14 | 0.44 |
| high | -5% | -0.10% | -0.10 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 1.413% | 74.5% | 1246 |
| AXSM@2015-11-19 | AXSM | 1.173% | 61.8% | 459 |
| SNTA@2007-02-06 | MDGL | -1.009% | -53.2% | 1087 |
| AKBA@2014-03-20 | AKBA | 0.917% | 48.3% | 168 |
| GTHX@2017-05-17 | GTHX | 0.879% | 46.3% | 861 |
| VNDA@2006-04-12 | VNDA | 0.807% | 42.5% | 1998 |
| PCYC@2004-01-02 | PCYC | 0.733% | 38.6% | 186 |
| RDUS@2014-06-06 | RDUS | -0.729% | -38.4% | 1160 |
| ITCI@2014-01-31 | ITCI | -0.691% | -36.4% | 1403 |
| OPK@2007-06-13 | OPK | 0.678% | 35.7% | 674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.06438 | 101.1% | 6.5094% | 34.3% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.10184 | -63.6% | -6.4758% | -34.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01829 | 295.4% | -5.4047% | -28.5% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.07471 | 70.5% | 5.2706% | 27.8% |  |
| 2020-10-08 | CYTK@2004-04-29 | CYTK | 0.11753 | -42.1% | -4.9532% | -26.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.02476 | 199.7% | -4.9462% | -26.1% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.11584 | 40.9% | 4.7362% | 25.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.05898 | 74.1% | 4.3728% | 23.1% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.05211 | -75.5% | -3.9342% | -20.8% |  |
| 2020-03-17 | EPZM@2013-05-31 | EPZM | 0.16776 | 20.6% | 3.4501% | 18.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 1.79 | nan |

## Trials

Trials in this window, every evaluation counted: **33,980**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
