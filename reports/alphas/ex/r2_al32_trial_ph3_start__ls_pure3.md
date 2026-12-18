# r2_al32_trial_ph3_start__ls_pure3

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; pure Phase 3 trials only, x = 1 / (1 + n), held 63 sessions; control group: E_drug names with a Phase 3 registration in the trailing 1,008 sessions only.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.90 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.90 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 93% / 13% / 73% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.18 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 74% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.28 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.76 |
| Sharpe, net, traded one session later | 0.77 |
| Sharpe, net of the cost model ($100M) | 0.40 |
| annual return, net of 5 bps | 4.85% |
| daily turnover | 3.8% |
| cost-model cost a year | 2.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.73% / 1.84% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.50 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.73 | 0.40 |
| residual Sharpe after momentum and reversal | 0.90 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.63 |
| rank IC x 100 | 0.26 | 0.96 |
| IC t-stat | 1.18 | 3.21 |
| P&L t-stat, gross, unsmoothed | 2.28 | 1.29 |
| Sharpe, gross, best-net half-life | 0.87 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 | 0.42 |
| best-net half-life | 40 | 40 |
| style R² | 0.01 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.87 | **0.90** | 0.03 | -0.08 | 0.00 |
| unsmoothed (h0) | 0.73 | 0.77 | -0.03 | -0.06 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | -0.02 | -0.02 | 0.05 | 0.00 | 0.01 | 0.06 | 0.02 | -0.02 | -0.02 | -0.02 | 0.03 | -0.06 | -0.03 | 0.01 | 0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.56 | 0.73 | 3.55% | 0.83% | 6.6% |
| 2 | 0.62 | 0.76 | 3.92% | 0.65% | 5.1% |
| 5 | 0.62 | 0.75 | 3.95% | 0.58% | 4.6% |
| 10 | 0.65 | 0.77 | 4.14% | 0.54% | 4.3% |
| 20 | 0.72 | 0.83 | 4.55% | 0.50% | 4.0% |
| 40 | 0.76 | 0.87 | 4.85% | 0.47% | 3.8% |
| 60 | 0.70 | 0.81 | 4.59% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.29 | 0.30 | 0.30 | 0.27 | 0.27 | 0.26 | 0.20 | 0.20 | 0.21 | 0.16 | 0.14 | 0.15 | 0.12 | 0.08 | 0.08 | 0.10 | 0.07 | 0.10 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.74 | 1.03 | 0.90 | 0.43 | 0.21 | 1.03 | 0.90 |
| 2013 | 0.38 | 0.40 | 0.29 | 0.76 | 0.57 | 0.40 | 0.29 |
| 2014 | -0.34 | -1.19 | -1.29 | -0.27 | -0.43 | -1.19 | -1.29 |
| 2015 | 0.68 | 2.12 | 1.99 | 0.79 | 0.57 | 2.12 | 1.99 |
| 2016 | 0.34 | 0.06 | -0.07 | -0.43 | -0.60 | 0.06 | -0.07 |
| 2017 | -1.25 | -0.14 | -0.25 | -0.17 | -0.33 | -0.14 | -0.25 |
| 2018 | 0.88 | 2.43 | 2.31 | 1.72 | 1.54 | 2.43 | 2.31 |
| 2019 | 0.72 | 1.89 | 1.80 | 1.97 | 1.82 | 1.89 | 1.80 |
| 2020 | 0.18 | -0.05 | -0.16 | 0.61 | 0.45 | -0.05 | -0.16 |
| 2021 | 0.26 | 2.09 | 1.99 | 1.67 | 1.52 | 2.09 | 1.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.87

- Top 1% of name-days: 93% of the gross P&L (13% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 5.13% against 5.58%).
- Against the market: long side 3.73% a year (Sharpe 0.38), short side 1.84% (Sharpe 0.21; positive = its names lagged the market); long share 67%. Raw: long 11.59%, short -6.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 2.41% | 0.54 | 0.23 |
| mid | 25% | 1.38% | 0.31 | 0.30 |
| high | 32% | 1.79% | 0.53 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.790% | 14.2% | 695 |
| PCYC@2004-01-02 |  | 0.594% | 10.6% | 857 |
| AVII@2004-01-02 | SRPT | -0.548% | -9.8% | 1824 |
| ESPR@2013-06-26 | ESPR | 0.543% | 9.7% | 1492 |
| INSY@2013-05-02 | INSY | 0.474% | 8.5% | 1166 |
| BTAI@2018-03-08 | BTAI | 0.461% | 8.3% | 442 |
| ARIA@2004-01-02 |  | 0.459% | 8.2% | 1113 |
| GILD@2004-01-02 | GILD | 0.431% | 7.7% | 2517 |
| RARX@2016-10-26 |  | 0.430% | 7.7% | 143 |
| MNK@2013-07-01 | MNK | 0.421% | 7.5% | 1302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.04219 | 101.1% | 4.2658% | 7.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.03860 | 70.5% | 2.7232% | 4.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00804 | 295.4% | -2.3763% | -4.3% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.03038 | 74.1% | 2.2525% | 4.0% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.04943 | 40.9% | 2.0208% | 3.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.02294 | 86.9% | 1.9925% | 3.6% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.03113 | -63.6% | -1.9797% | -3.6% |  |
| 2014-10-27 | AVII@2004-01-02 | SRPT | 0.05813 | -32.5% | -1.8876% | -3.4% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.02579 | -66.0% | 1.7020% | 3.1% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.03164 | 49.0% | 1.5489% | 2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: 113% of the gross P&L (13% of the absolute contributions); top 10 names: 60%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 5.07% against 4.63%).
- Against the market: long side 3.51% a year (Sharpe 0.36), short side 1.09% (Sharpe 0.12; positive = its names lagged the market); long share 76%. Raw: long 11.37%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.85% | 0.46 | 0.21 |
| mid | 27% | 1.27% | 0.28 | 0.30 |
| high | 33% | 1.51% | 0.44 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.678% | 14.6% | 783 |
| ESPR@2013-06-26 | ESPR | 0.673% | 14.5% | 1458 |
| AXSM@2015-11-19 | AXSM | 0.636% | 13.7% | 695 |
| VNDA@2006-04-12 | VNDA | 0.540% | 11.7% | 2098 |
| MNK@2013-07-01 | MNK | 0.508% | 11.0% | 1302 |
| OPK@2007-06-13 | OPK | 0.466% | 10.1% | 1321 |
| AKBA@2014-03-20 | AKBA | 0.382% | 8.3% | 168 |
| AVII@2004-01-02 | SRPT | -0.372% | -8.0% | 1824 |
| ITCI@2014-01-31 | ITCI | -0.370% | -8.0% | 1595 |
| SNTA@2007-02-06 | MDGL | -0.365% | -7.9% | 1025 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.03350 | 101.1% | 3.3864% | 7.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00960 | 295.4% | -2.8357% | -6.1% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.03363 | -75.5% | -2.5390% | -5.5% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.03886 | -63.6% | -2.4714% | -5.3% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.03026 | 74.1% | 2.2439% | 4.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.02914 | 70.5% | 2.0559% | 4.4% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.02644 | -71.0% | -1.8777% | -4.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.02799 | 64.9% | 1.8159% | 3.9% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.04392 | 40.9% | 1.7955% | 3.9% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.02686 | 63.2% | 1.6984% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **35,072**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
