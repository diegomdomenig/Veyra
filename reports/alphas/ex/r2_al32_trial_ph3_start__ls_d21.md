# r2_al32_trial_ph3_start__ls_d21

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + n), held from 21 to 62 sessions after the registration; control group: E_drug names with a Phase 3 registration in the trailing 1,008 sessions only.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.85 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.81 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 107% / 13% / 62% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.03 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 78% |
| event IC (scored names only), mean / t-stat | -0.0037 / -0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.28 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.70 |
| Sharpe, net, traded one session later | 0.72 |
| Sharpe, net of the cost model ($100M) | 0.36 |
| annual return, net of 5 bps | 4.22% |
| daily turnover | 3.8% |
| cost-model cost a year | 2.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.56% / 1.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.61.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.46 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.46 |
| residual Sharpe after momentum and reversal | 0.85 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.70 |
| rank IC x 100 | 0.01 | 0.83 |
| IC t-stat | 0.03 | 2.77 |
| P&L t-stat, gross, unsmoothed | 2.28 | 1.46 |
| Sharpe, gross, best-net half-life | 0.82 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 | 0.34 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.82 | **0.85** | 0.01 | -0.07 | 0.00 |
| unsmoothed (h0) | 0.74 | 0.79 | -0.03 | -0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | -0.02 | -0.05 | 0.08 | -0.00 | -0.00 | 0.07 | 0.01 | -0.02 | -0.05 | -0.02 | 0.02 | -0.05 | -0.01 | 0.02 | 0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.54 | 0.74 | 3.33% | 1.03% | 8.2% |
| 2 | 0.56 | 0.72 | 3.48% | 0.75% | 6.0% |
| 5 | 0.56 | 0.71 | 3.52% | 0.66% | 5.2% |
| 10 | 0.58 | 0.72 | 3.64% | 0.59% | 4.7% |
| 20 | 0.64 | 0.76 | 3.90% | 0.53% | 4.2% |
| 40 | 0.70 | 0.82 | 4.22% | 0.48% | 3.8% |
| 60 | 0.68 | 0.79 | 4.11% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.02 | -0.05 | -0.07 | -0.09 | -0.09 | -0.03 | -0.14 | -0.12 | -0.10 | -0.10 | -0.17 | -0.17 | -0.23 | -0.22 | -0.16 | -0.17 | -0.16 | -0.15 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.38 | 0.09 | -0.04 | 0.09 | -0.17 | 0.09 | -0.04 |
| 2013 | -0.09 | 0.69 | 0.57 | 0.58 | 0.37 | 0.69 | 0.57 |
| 2014 | -0.87 | -1.07 | -1.18 | -0.08 | -0.28 | -1.07 | -1.18 |
| 2015 | 0.73 | 1.87 | 1.75 | 1.63 | 1.37 | 1.87 | 1.75 |
| 2016 | 0.41 | 0.39 | 0.25 | -0.02 | -0.20 | 0.39 | 0.25 |
| 2017 | -0.50 | -0.05 | -0.17 | -0.18 | -0.38 | -0.05 | -0.17 |
| 2018 | 0.66 | 2.64 | 2.51 | 1.65 | 1.42 | 2.64 | 2.51 |
| 2019 | 0.14 | 1.12 | 1.00 | 0.68 | 0.45 | 1.12 | 1.00 |
| 2020 | -0.17 | -0.18 | -0.28 | 0.38 | 0.20 | -0.18 | -0.28 |
| 2021 | 0.13 | 2.74 | 2.62 | 2.63 | 2.46 | 2.74 | 2.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.82

- Top 1% of name-days: 107% of the gross P&L (13% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 4.37% against 4.95%).
- Against the market: long side 3.56% a year (Sharpe 0.39), short side 1.39% (Sharpe 0.16; positive = its names lagged the market); long share 72%. Raw: long 11.43%, short -6.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 2.89% | 0.68 | 0.21 |
| mid | 14% | 0.69% | 0.16 | 0.28 |
| high | 28% | 1.38% | 0.40 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.706% | 14.3% | 695 |
| BTAI@2018-03-08 | BTAI | 0.571% | 11.5% | 442 |
| GILD@2004-01-02 | GILD | 0.551% | 11.1% | 2517 |
| LLY@2004-01-02 | LLY | 0.448% | 9.0% | 2517 |
| SGEN@2004-01-02 | SGEN | -0.423% | -8.5% | 2517 |
| TGTX@2013-05-30 | TGTX | 0.413% | 8.3% | 1579 |
| SRNE@2013-10-25 | SRNE | 0.402% | 8.1% | 379 |
| ESPR@2013-06-26 | ESPR | 0.387% | 7.8% | 1492 |
| PG@2004-01-02 | PG | -0.382% | -7.7% | 1503 |
| PCYC@2004-01-02 |  | 0.376% | 7.6% | 857 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.03340 | 86.9% | 2.9014% | 5.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00899 | 295.4% | -2.6572% | -5.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.03349 | 70.5% | 2.3629% | 4.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.01014 | 230.9% | 2.3410% | 4.7% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.05088 | 40.9% | 2.0802% | 4.2% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02601 | 74.1% | 1.9284% | 3.9% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.04981 | 36.0% | 1.7948% | 3.6% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.03509 | 49.0% | 1.7178% | 3.5% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.02578 | -63.6% | -1.6395% | -3.3% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.02417 | -66.0% | 1.5952% | 3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 143% of the gross P&L (14% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 5.29% against 4.61%).
- Against the market: long side 3.74% a year (Sharpe 0.39), short side 0.83% (Sharpe 0.10; positive = its names lagged the market); long share 82%. Raw: long 11.61%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 1.28% | 0.33 | 0.19 |
| mid | 16% | 0.73% | 0.17 | 0.27 |
| high | 57% | 2.61% | 0.71 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.504% | -10.9% | 1595 |
| ACAD@2004-05-27 | ACAD | 0.491% | 10.7% | 1664 |
| AVII@2004-01-02 | SRPT | -0.487% | -10.6% | 1824 |
| PCYC@2004-01-02 |  | 0.485% | 10.5% | 783 |
| ESPR@2013-06-26 | ESPR | 0.481% | 10.4% | 1458 |
| MNK@2013-07-01 | MNK | 0.460% | 10.0% | 1302 |
| BTAI@2018-03-08 | BTAI | 0.412% | 8.9% | 442 |
| VRTX@2004-01-02 | VRTX | 0.410% | 8.9% | 2517 |
| VNDA@2006-04-12 | VNDA | 0.407% | 8.8% | 2098 |
| SRNE@2013-10-25 | SRNE | 0.363% | 7.9% | 379 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.05738 | -63.6% | -3.6487% | -7.9% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.03855 | -75.5% | -2.9104% | -6.3% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.05627 | 40.9% | 2.3004% | 5.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00770 | 295.4% | -2.2740% | -4.9% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.03204 | 61.9% | 1.9836% | 4.3% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.03722 | 49.0% | 1.8220% | 4.0% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.02786 | 63.2% | 1.7617% | 3.8% |  |
| 2021-07-19 | CYTK@2004-04-29 | CYTK | 0.04315 | 40.4% | 1.7436% | 3.8% |  |
| 2021-08-09 | AXSM@2015-11-19 | AXSM | 0.03638 | -46.5% | -1.6918% | -3.7% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.02370 | -71.0% | -1.6827% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **78,668**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
