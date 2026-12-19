# r2_al32_trial_ph3_start__small

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + n), held 63 sessions; E_drug names at or below the E_drug median of 63-session dollar volume at t-1 only.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.24 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 280% / 16% / 224% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.47 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0117 / -0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 1.38% |
| daily turnover | 4.4% |
| cost-model cost a year | 4.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.52% / -1.32% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.17 | 0.15 |
| residual Sharpe after momentum and reversal | 0.24 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.43 |
| rank IC x 100 | 0.41 | 0.97 |
| IC t-stat | 1.47 | 2.92 |
| P&L t-stat, gross, unsmoothed | 0.52 | 0.50 |
| Sharpe, gross, best-net half-life | 0.26 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.26 | **0.24** | 0.07 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.17 | 0.15 | 0.07 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.01 | 0.00 | -0.03 | 0.02 | 0.04 | 0.03 | 0.01 | 0.05 | -0.02 | -0.06 | -0.05 | 0.02 | -0.06 | 0.03 | 0.02 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.17 | 0.28% | 1.20% | 9.5% |
| 2 | -0.07 | 0.04 | -0.71% | 0.92% | 7.3% |
| 5 | -0.12 | -0.02 | -1.21% | 0.80% | 6.4% |
| 10 | 0.04 | 0.14 | 0.43% | 0.74% | 5.8% |
| 20 | 0.12 | 0.21 | 1.11% | 0.66% | 5.2% |
| 40 | 0.16 | 0.26 | 1.41% | 0.58% | 4.6% |
| 60 | 0.16 | 0.26 | 1.38% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.26 | 0.29 | 0.40 | 0.39 | 0.38 | 0.31 | 0.25 | 0.27 | 0.34 | 0.28 | 0.37 | 0.37 | 0.36 | 0.34 | 0.18 | 0.16 | 0.27 | 0.26 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | -0.30 | -0.38 | 0.06 | -0.11 | -0.30 | -0.38 |
| 2013 | -0.38 | 0.26 | 0.17 | -0.26 | -0.41 | 0.26 | 0.17 |
| 2014 | -0.66 | -0.88 | -0.98 | -0.69 | -0.80 | -0.88 | -0.98 |
| 2015 | 0.25 | 1.65 | 1.55 | 0.35 | 0.17 | 1.65 | 1.55 |
| 2016 | 0.63 | 0.02 | -0.10 | -0.97 | -1.11 | 0.02 | -0.10 |
| 2017 | 1.58 | -0.07 | -0.17 | 0.79 | 0.67 | -0.07 | -0.17 |
| 2018 | -0.13 | 0.82 | 0.71 | -0.36 | -0.53 | 0.82 | 0.71 |
| 2019 | 0.78 | 1.36 | 1.27 | 1.29 | 1.18 | 1.36 | 1.27 |
| 2020 | -0.42 | -0.91 | -0.99 | 0.40 | 0.26 | -0.91 | -0.99 |
| 2021 | 1.36 | 1.26 | 1.16 | 0.65 | 0.52 | 1.26 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.26

- Top 1% of name-days: 280% of the gross P&L (16% of the absolute contributions); top 10 names: 224%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 3.10% against 2.18%).
- Against the market: long side 3.52% a year (Sharpe 0.28), short side -1.32% (Sharpe -0.12; positive = its names lagged the market); long share 160%. Raw: long 11.39%, short -9.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.67% | 0.11 | 0.45 |
| mid | 102% | 2.22% | 0.36 | 0.47 |
| high | -32% | -0.71% | -0.29 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 1.290% | 59.1% | 615 |
| JAZZ@2007-06-01 | JAZZ | 0.803% | 36.8% | 471 |
| PCRX@2011-02-03 | PCRX | 0.793% | 36.3% | 2008 |
| BTAI@2018-03-08 | BTAI | 0.725% | 33.2% | 442 |
| TGTX@2013-05-30 | TGTX | 0.620% | 28.4% | 1478 |
| PCYC@2004-01-02 | PCYC | 0.583% | 26.7% | 404 |
| ESPR@2013-06-26 | ESPR | 0.566% | 25.9% | 1708 |
| AGIO@2013-07-24 | AGIO | -0.500% | -22.9% | 1622 |
| AVII@2004-01-02 | SRPT | -0.475% | -21.8% | 777 |
| RARE@2014-01-31 | RARE | 0.473% | 21.7% | 1350 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.02704 | 199.7% | -5.3999% | -24.8% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.06079 | 70.5% | 4.2888% | 19.7% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.04567 | 86.9% | 3.9671% | 18.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.01692 | 230.9% | 3.9075% | 17.9% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.04590 | -63.6% | -2.9186% | -13.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.01013 | 281.1% | -2.8485% | -13.1% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.04196 | 63.2% | 2.6531% | 12.2% |  |
| 2013-06-03 | SNTA@2007-02-06 | SNTA | 0.07164 | -34.0% | -2.4367% | -11.2% |  |
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.07992 | -29.9% | -2.3882% | -11.0% |  |
| 2013-12-23 | TSRO@2012-06-28 | TSRO | 0.09163 | -24.7% | -2.2678% | -10.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: 366% of the gross P&L (20% of the absolute contributions); top 10 names: 238%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 3.77% against 1.72%).
- Against the market: long side 2.55% a year (Sharpe 0.18), short side -0.85% (Sharpe -0.08; positive = its names lagged the market); long share 151%. Raw: long 10.12%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.98% | 0.13 | 0.50 |
| mid | 51% | 0.88% | 0.11 | 0.43 |
| high | -8% | -0.14% | -0.14 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 1.413% | 82.3% | 1246 |
| AXSM@2015-11-19 | AXSM | 1.173% | 68.3% | 459 |
| SNTA@2007-02-06 | MDGL | -1.010% | -58.8% | 1080 |
| AKBA@2014-03-20 | AKBA | 0.917% | 53.4% | 168 |
| GTHX@2017-05-17 | GTHX | 0.879% | 51.2% | 861 |
| VNDA@2006-04-12 | VNDA | 0.807% | 47.0% | 1998 |
| RDUS@2014-06-06 | RDUS | -0.729% | -42.5% | 1160 |
| ITCI@2014-01-31 | ITCI | -0.691% | -40.3% | 1403 |
| OPK@2007-06-13 | OPK | 0.678% | 39.5% | 674 |
| BTAI@2018-03-08 | BTAI | 0.651% | 37.9% | 405 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.06438 | 101.1% | 6.5094% | 38.0% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.10184 | -63.6% | -6.4758% | -37.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01829 | 295.4% | -5.4047% | -31.5% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.07471 | 70.5% | 5.2706% | 30.7% |  |
| 2020-10-08 | CYTK@2004-04-29 | CYTK | 0.11753 | -42.1% | -4.9532% | -28.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.02475 | 199.7% | -4.9434% | -28.8% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.11584 | 40.9% | 4.7362% | 27.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.05898 | 74.1% | 4.3728% | 25.5% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.05211 | -75.5% | -3.9342% | -22.9% |  |
| 2020-03-17 | EPZM@2013-05-31 | EPZM | 0.16776 | 20.6% | 3.4501% | 20.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 1.79 | nan |

## Trials

Trials in this window, every evaluation counted: **79,333**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
