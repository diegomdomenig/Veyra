# r2_al32_trial_ph3_start__lsctrl

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + n), held 63 sessions; control group: E_drug names with a Phase 3 registration in the trailing 1,008 sessions only.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.81 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.81 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 106% / 13% / 58% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 1.05 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 72% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.68 |
| Sharpe, net, traded one session later | 0.70 |
| Sharpe, net of the cost model ($100M) | 0.30 |
| annual return, net of 5 bps | 4.38% |
| daily turnover | 3.8% |
| cost-model cost a year | 2.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.64% / 1.46% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.49 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.56 | 0.29 |
| residual Sharpe after momentum and reversal | 0.81 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.60 |
| rank IC x 100 | 0.24 | 0.83 |
| IC t-stat | 1.05 | 2.79 |
| P&L t-stat, gross, unsmoothed | 1.74 | 0.93 |
| Sharpe, gross, best-net half-life | 0.79 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 | 0.41 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.79 | **0.81** | 0.07 | -0.08 | 0.00 |
| unsmoothed (h0) | 0.56 | 0.59 | 0.01 | -0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.00 | -0.02 | 0.04 | 0.02 | 0.04 | 0.07 | 0.03 | -0.02 | -0.04 | -0.03 | 0.02 | -0.05 | -0.01 | 0.02 | 0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.39 | 0.56 | 2.49% | 0.84% | 6.7% |
| 2 | 0.45 | 0.59 | 2.88% | 0.65% | 5.2% |
| 5 | 0.45 | 0.58 | 2.93% | 0.58% | 4.6% |
| 10 | 0.51 | 0.63 | 3.27% | 0.55% | 4.3% |
| 20 | 0.60 | 0.72 | 3.83% | 0.51% | 4.1% |
| 40 | 0.68 | 0.79 | 4.38% | 0.49% | 3.8% |
| 60 | 0.64 | 0.75 | 4.23% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.28 | 0.29 | 0.28 | 0.28 | 0.27 | 0.29 | 0.22 | 0.24 | 0.22 | 0.16 | 0.13 | 0.19 | 0.15 | 0.11 | 0.10 | 0.11 | 0.02 | 0.06 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.07 | 1.10 | 0.96 | 0.67 | 0.45 | 1.10 | 0.96 |
| 2013 | 0.56 | 1.13 | 1.01 | 1.03 | 0.85 | 1.13 | 1.01 |
| 2014 | -0.50 | -0.97 | -1.07 | -0.35 | -0.50 | -0.97 | -1.07 |
| 2015 | 0.53 | 1.67 | 1.54 | 0.64 | 0.42 | 1.67 | 1.54 |
| 2016 | 0.19 | -0.26 | -0.38 | -0.65 | -0.82 | -0.26 | -0.38 |
| 2017 | -1.28 | -0.52 | -0.63 | -0.35 | -0.50 | -0.52 | -0.63 |
| 2018 | 0.83 | 2.33 | 2.21 | 1.67 | 1.49 | 2.33 | 2.21 |
| 2019 | 0.58 | 1.51 | 1.42 | 1.52 | 1.36 | 1.51 | 1.42 |
| 2020 | 0.16 | -0.11 | -0.22 | 0.24 | 0.08 | -0.11 | -0.22 |
| 2021 | 0.22 | 2.22 | 2.11 | 1.26 | 1.12 | 2.22 | 2.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.79

- Top 1% of name-days: 106% of the gross P&L (13% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 4.63% against 5.11%).
- Against the market: long side 3.64% a year (Sharpe 0.37), short side 1.46% (Sharpe 0.16; positive = its names lagged the market); long share 71%. Raw: long 11.51%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.97% | 0.43 | 0.24 |
| mid | 32% | 1.61% | 0.36 | 0.31 |
| high | 30% | 1.53% | 0.47 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.701% | 13.7% | 695 |
| PCYC@2004-01-02 |  | 0.587% | 11.5% | 857 |
| AVII@2004-01-02 | SRPT | -0.522% | -10.2% | 1824 |
| ESPR@2013-06-26 | ESPR | 0.492% | 9.6% | 1492 |
| ARIA@2004-01-02 |  | 0.460% | 9.0% | 1113 |
| BTAI@2018-03-08 | BTAI | 0.453% | 8.9% | 442 |
| INSY@2013-05-02 | INSY | 0.441% | 8.6% | 1166 |
| KPTI@2013-11-06 | KPTI | -0.420% | -8.2% | 1455 |
| RARX@2016-10-26 |  | 0.406% | 7.9% | 143 |
| TGTX@2013-05-30 | TGTX | 0.392% | 7.7% | 1579 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.03985 | 101.1% | 4.0293% | 7.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01063 | 295.4% | -3.1412% | -6.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.03541 | 70.5% | 2.4982% | 4.9% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.04992 | 40.9% | 2.0410% | 4.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02720 | 74.1% | 2.0166% | 3.9% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.02243 | 86.9% | 1.9481% | 3.8% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.02884 | -66.0% | 1.9028% | 3.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00811 | 230.9% | 1.8721% | 3.7% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.02773 | -63.6% | -1.7636% | -3.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02031 | 77.5% | -1.5748% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: 127% of the gross P&L (13% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 4.23% against 3.58%).
- Against the market: long side 2.68% a year (Sharpe 0.27), short side 0.86% (Sharpe 0.10; positive = its names lagged the market); long share 76%. Raw: long 10.55%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.22% | 0.30 | 0.22 |
| mid | 20% | 0.70% | 0.15 | 0.31 |
| high | 46% | 1.66% | 0.49 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.633% | 17.7% | 783 |
| ESPR@2013-06-26 | ESPR | 0.610% | 17.0% | 1458 |
| AXSM@2015-11-19 | AXSM | 0.577% | 16.1% | 695 |
| VNDA@2006-04-12 | VNDA | 0.542% | 15.1% | 2098 |
| OPK@2007-06-13 | OPK | 0.475% | 13.3% | 1321 |
| MNK@2013-07-01 | MNK | 0.422% | 11.8% | 1302 |
| SNTA@2007-02-06 | MDGL | -0.412% | -11.5% | 1025 |
| ITCI@2014-01-31 | ITCI | -0.408% | -11.4% | 1595 |
| AKBA@2014-03-20 | AKBA | 0.394% | 11.0% | 168 |
| RDUS@2014-06-06 | RDUS | -0.388% | -10.8% | 983 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01210 | 295.4% | -3.5758% | -10.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.03042 | 101.1% | 3.0752% | 8.6% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.03874 | -63.6% | -2.4634% | -6.9% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.03057 | -75.5% | -2.3080% | -6.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02617 | 74.1% | 1.9401% | 5.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.02667 | 70.5% | 1.8818% | 5.3% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.04399 | 40.9% | 1.7986% | 5.0% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.02903 | 61.9% | 1.7974% | 5.0% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.02326 | -71.0% | -1.6514% | -4.6% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.02469 | 63.2% | 1.5615% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **35,548**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
