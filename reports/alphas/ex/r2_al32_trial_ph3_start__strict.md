# r2_al32_trial_ph3_start__strict

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; sponsors matched by exact name only (catalogue D7), x = 1 / (1 + n), held 63 sessions.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.13** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.13 / 0.00 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.28 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 697% / 24% / 571% |
| rank IC (1 session ahead), mean | 0.0136 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.37 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0025 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.04 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 4.3% |
| cost-model cost a year | 4.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.02% / -0.98% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 8% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.12 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.01 | -0.02 |
| residual Sharpe after momentum and reversal | 0.13 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.21 |
| rank IC x 100 | 1.36 | 0.91 |
| IC t-stat | 3.37 | 2.67 |
| P&L t-stat, gross, unsmoothed | -0.04 | -0.07 |
| Sharpe, gross, best-net half-life | 0.13 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.05 |
| best-net half-life | 20 | 20 |
| style R² | 0.02 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.13 | **0.13** | 0.08 | -0.04 | 0.00 |
| unsmoothed (h0) | -0.01 | 0.00 | 0.04 | -0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.01 | 0.04 | -0.04 | 0.02 | 0.06 | 0.04 | 0.04 | 0.05 | -0.01 | -0.06 | -0.04 | -0.01 | -0.06 | 0.03 | 0.02 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | -0.01 | -1.16% | 0.83% | 6.6% |
| 2 | -0.19 | -0.09 | -1.65% | 0.65% | 5.2% |
| 5 | -0.17 | -0.08 | -1.50% | 0.60% | 4.8% |
| 10 | -0.12 | -0.02 | -0.99% | 0.56% | 4.4% |
| 20 | 0.03 | 0.13 | 0.26% | 0.54% | 4.3% |
| 40 | -0.01 | 0.08 | -0.11% | 0.51% | 4.0% |
| 60 | -0.09 | 0.00 | -0.72% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.36 | 1.34 | 1.33 | 1.37 | 1.35 | 1.33 | 1.36 | 1.31 | 1.27 | 1.30 | 1.21 | 1.23 | 1.25 | 1.19 | 1.23 | 1.29 | 1.28 | 1.30 | 1.27 | 1.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.70 | -0.53 | -0.61 | 0.12 | 0.01 | -0.53 | -0.61 |
| 2013 | 0.71 | 0.26 | 0.17 | -1.06 | -1.16 | 0.26 | 0.17 |
| 2014 | 0.42 | -0.03 | -0.13 | -0.07 | -0.19 | -0.03 | -0.13 |
| 2015 | 0.24 | 0.72 | 0.61 | -0.18 | -0.35 | 0.72 | 0.61 |
| 2016 | 1.64 | -1.08 | -1.18 | -1.67 | -1.81 | -1.08 | -1.18 |
| 2017 | 1.66 | -0.24 | -0.34 | 0.48 | 0.36 | -0.24 | -0.34 |
| 2018 | 0.91 | 0.62 | 0.51 | -0.05 | -0.19 | 0.62 | 0.51 |
| 2019 | 1.95 | 1.10 | 1.00 | 1.21 | 1.10 | 1.10 | 1.00 |
| 2020 | 1.34 | -0.54 | -0.63 | 0.11 | -0.02 | -0.54 | -0.63 |
| 2021 | 2.16 | 0.97 | 0.89 | 0.44 | 0.34 | 0.97 | 0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.13

- Top 1% of name-days: 697% of the gross P&L (24% of the absolute contributions); top 10 names: 571%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 2.07% against 1.03%).
- Against the market: long side 2.02% a year (Sharpe 0.16), short side -0.98% (Sharpe -0.10; positive = its names lagged the market); long share 195%. Raw: long 8.92%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.00 | 0.38 |
| mid | 71% | 0.74% | 0.12 | 0.37 |
| high | 27% | 0.28% | 0.09 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.977% | 94.5% | 695 |
| PCYC@2004-01-02 |  | 0.910% | 88.0% | 687 |
| ISIS@2004-01-02 | IONS | 0.844% | 81.6% | 2347 |
| ESPR@2013-06-26 | ESPR | 0.805% | 77.8% | 1762 |
| SNTA@2007-02-06 | MDGL | -0.719% | -69.5% | 1271 |
| OPK@2007-06-13 | OPK | 0.690% | 66.7% | 1234 |
| BTAI@2018-03-08 | BTAI | 0.680% | 65.8% | 442 |
| RARE@2014-01-31 | RARE | 0.658% | 63.6% | 1742 |
| CLVS@2011-11-16 | CLVS | 0.546% | 52.8% | 1810 |
| ACAD@2004-05-27 | ACAD | 0.516% | 49.9% | 2158 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.08675 | -63.6% | -5.5164% | -53.4% |  |
| 2013-06-03 | SNTA@2007-02-06 | SNTA | 0.11901 | -34.0% | -4.0476% | -39.2% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.03964 | 86.9% | 3.4429% | 33.3% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.04743 | 70.5% | 3.3459% | 32.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00984 | 295.4% | -2.9085% | -28.2% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.03885 | 74.1% | 2.8804% | 27.9% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.04354 | 63.2% | 2.7535% | 26.7% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.03888 | 64.9% | 2.5223% | 24.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00802 | 281.1% | -2.2535% | -21.8% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.02801 | -75.5% | -2.1149% | -20.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: -4088% of the gross P&L (27% of the absolute contributions); top 10 names: -2811%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 1.37% against -0.12%).
- Against the market: long side 0.45% a year (Sharpe 0.04), short side -0.58% (Sharpe -0.06; positive = its names lagged the market); long share -340%. Raw: long 7.31%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 291% | -0.34% | -0.06 | 0.35 |
| mid | 428% | -0.51% | -0.08 | 0.35 |
| high | -619% | 0.73% | 0.22 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 1.081% | -916.8% | 1759 |
| AXSM@2015-11-19 | AXSM | 0.900% | -763.0% | 695 |
| SNTA@2007-02-06 | MDGL | -0.778% | 659.9% | 1168 |
| PCYC@2004-01-02 |  | 0.699% | -592.5% | 510 |
| AKBA@2014-03-20 | AKBA | 0.664% | -563.0% | 168 |
| VNDA@2006-04-12 | VNDA | 0.658% | -557.5% | 1947 |
| ISIS@2004-01-02 | IONS | 0.638% | -540.7% | 2167 |
| RARE@2014-01-31 | RARE | 0.638% | -540.6% | 1739 |
| ITCI@2014-01-31 | ITCI | -0.622% | 527.6% | 1592 |
| MGNX@2013-10-10 | MGNX | -0.561% | 475.7% | 1739 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.08117 | -63.6% | -5.1618% | 438.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.04915 | 101.1% | 4.9689% | -421.8% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.05364 | 74.1% | 3.9771% | -337.6% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.05059 | 63.2% | 3.1988% | -271.6% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.04215 | -75.5% | -3.1827% | 270.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.04469 | 70.5% | 3.1530% | -267.7% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.04778 | 64.9% | 3.0992% | -263.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.03024 | -89.9% | -2.7173% | 230.7% | yes |
| 2021-03-09 | ACAD@2004-05-27 | ACAD | 0.05939 | -45.3% | -2.6934% | 228.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00839 | 295.4% | -2.4797% | 210.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.40 | 1.00 | 1.26 |

## Trials

Trials in this window, every evaluation counted: **34,638**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
