# r2_al32_trial_ph3_start__ls_z

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + n), held 63 sessions, z-scored; control group: E_drug names with a Phase 3 registration in the trailing 1,008 sessions only.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.64 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.61 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 127% / 17% / 82% |
| rank IC (1 session ahead), mean | 0.0079 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.95 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 72% |
| event IC (scored names only), mean / t-stat | -0.0017 / -0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 4.76% |
| daily turnover | 4.6% |
| cost-model cost a year | 4.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.63% / 0.97% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.63 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.50 | 0.50 |
| residual Sharpe after momentum and reversal | 0.64 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.58 |
| rank IC x 100 | 0.79 | 0.72 |
| IC t-stat | 2.95 | 2.54 |
| P&L t-stat, gross, unsmoothed | 1.57 | 1.56 |
| Sharpe, gross, best-net half-life | 0.64 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.56 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.64 | **0.64** | 0.19 | -0.11 | 0.01 |
| unsmoothed (h0) | 0.50 | 0.51 | 0.14 | -0.11 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.00 | 0.04 | 0.02 | -0.01 | 0.04 | 0.10 | 0.06 | 0.08 | -0.02 | -0.04 | -0.04 | -0.00 | -0.07 | 0.02 | 0.02 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 0.50 | 3.19% | 1.04% | 8.2% |
| 2 | 0.39 | 0.50 | 3.44% | 0.80% | 6.3% |
| 5 | 0.38 | 0.48 | 3.40% | 0.71% | 5.6% |
| 10 | 0.41 | 0.51 | 3.67% | 0.65% | 5.2% |
| 20 | 0.48 | 0.58 | 4.26% | 0.61% | 4.9% |
| 40 | 0.54 | 0.64 | 4.76% | 0.58% | 4.6% |
| 60 | 0.48 | 0.57 | 4.22% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.79 | 0.80 | 0.82 | 0.87 | 0.79 | 0.70 | 0.72 | 0.63 | 0.65 | 0.64 | 0.57 | 0.51 | 0.57 | 0.49 | 0.45 | 0.43 | 0.44 | 0.37 | 0.31 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.62 | 1.65 | 1.54 | 1.33 | 1.15 | 1.65 | 1.54 |
| 2013 | 1.53 | 0.81 | 0.71 | 1.24 | 1.08 | 0.81 | 0.71 |
| 2014 | -0.60 | -0.77 | -0.86 | 0.17 | 0.04 | -0.77 | -0.86 |
| 2015 | 0.91 | 1.89 | 1.79 | 1.10 | 0.93 | 1.89 | 1.79 |
| 2016 | 0.93 | -0.56 | -0.66 | -0.86 | -1.01 | -0.56 | -0.66 |
| 2017 | -0.75 | -1.19 | -1.29 | -0.65 | -0.80 | -1.19 | -1.29 |
| 2018 | 1.06 | 1.65 | 1.54 | 0.93 | 0.78 | 1.65 | 1.54 |
| 2019 | 0.64 | 0.85 | 0.78 | 0.46 | 0.34 | 0.85 | 0.78 |
| 2020 | 0.49 | -0.17 | -0.27 | 0.16 | 0.03 | -0.17 | -0.27 |
| 2021 | 1.11 | 2.33 | 2.25 | 1.25 | 1.13 | 2.33 | 2.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.64

- Top 1% of name-days: 127% of the gross P&L (17% of the absolute contributions); top 10 names: 82%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 4.75% against 5.59%).
- Against the market: long side 4.63% a year (Sharpe 0.38), short side 0.97% (Sharpe 0.10; positive = its names lagged the market); long share 83%. Raw: long 12.48%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 1.54% | 0.25 | 0.32 |
| mid | 52% | 2.88% | 0.48 | 0.37 |
| high | 21% | 1.17% | 0.31 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.887% | 15.9% | 857 |
| ISIS@2004-01-02 | IONS | 0.818% | 14.6% | 2219 |
| RARX@2016-10-26 |  | 0.746% | 13.3% | 143 |
| BTAI@2018-03-08 | BTAI | 0.735% | 13.1% | 442 |
| ARIA@2004-01-02 |  | 0.692% | 12.4% | 1113 |
| MRNA@2018-12-07 | MRNA | 0.684% | 12.2% | 370 |
| AXSM@2015-11-19 | AXSM | 0.636% | 11.4% | 695 |
| SNTA@2007-02-06 | MDGL | -0.631% | -11.3% | 1025 |
| INSY@2013-05-02 | INSY | 0.607% | 10.9% | 1166 |
| AVII@2004-01-02 | SRPT | -0.604% | -10.8% | 1824 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.07300 | 101.1% | 7.3803% | 13.2% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.09314 | 40.9% | 3.8081% | 6.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.03856 | 97.6% | 3.7651% | 6.7% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.03275 | 86.9% | 2.8449% | 5.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00954 | 295.4% | -2.8179% | -5.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.03859 | 70.5% | 2.7222% | 4.9% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.04970 | 49.0% | 2.4333% | 4.4% |  |
| 2018-12-11 | CORT@2004-04-14 | CORT | 0.07150 | 32.3% | 2.3079% | 4.1% |  |
| 2013-06-03 | SNTA@2007-02-06 | SNTA | 0.06505 | -34.0% | -2.2123% | -4.0% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.03420 | 64.4% | -2.2014% | -3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: 168% of the gross P&L (18% of the absolute contributions); top 10 names: 67%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 5.42% against 4.47%).
- Against the market: long side 4.01% a year (Sharpe 0.33), short side 0.46% (Sharpe 0.05; positive = its names lagged the market); long share 90%. Raw: long 11.84%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 1.03% | 0.17 | 0.31 |
| mid | 43% | 1.91% | 0.30 | 0.36 |
| high | 34% | 1.53% | 0.38 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 1.166% | 26.1% | 783 |
| MGNX@2013-10-10 | MGNX | -0.715% | -16.0% | 1591 |
| RARX@2016-10-26 |  | 0.678% | 15.2% | 143 |
| BTAI@2018-03-08 | BTAI | 0.664% | 14.8% | 442 |
| SNTA@2007-02-06 | MDGL | -0.635% | -14.2% | 1025 |
| GTHX@2017-05-17 | GTHX | 0.629% | 14.1% | 294 |
| ESPR@2013-06-26 | ESPR | 0.628% | 14.0% | 1458 |
| AKBA@2014-03-20 | AKBA | 0.622% | 13.9% | 168 |
| KPTI@2013-11-06 | KPTI | -0.622% | -13.9% | 1455 |
| ISIS@2004-01-02 | IONS | 0.598% | 13.4% | 2059 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.06636 | 101.1% | 6.7088% | 15.0% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.06550 | -75.5% | -4.9449% | -11.1% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.10436 | 40.9% | 4.2666% | 9.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01113 | 295.4% | -3.2878% | -7.4% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.05165 | 49.0% | 2.5286% | 5.7% |  |
| 2017-01-09 | AVM@2004-01-02 | AMAG | 0.06699 | -35.6% | -2.3832% | -5.3% |  |
| 2014-10-27 | AVII@2004-01-02 | SRPT | 0.07223 | -32.5% | -2.3455% | -5.3% |  |
| 2012-01-11 | HGSI@2004-01-02 | HGSI | 0.12883 | 17.6% | 2.2621% | 5.1% |  |
| 2021-07-19 | CYTK@2004-04-29 | CYTK | 0.05240 | 40.4% | 2.1173% | 4.7% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02696 | 77.5% | -2.0906% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **79,053**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
