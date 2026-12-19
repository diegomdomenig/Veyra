# r2_al32_trial_ph3_start__ls_e504

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + n), held 63 sessions; control group: E_drug names with a Phase 3 registration in the trailing 504 sessions only.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.62 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.66 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 116% / 13% / 68% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.32 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 64% |
| event IC (scored names only), mean / t-stat | -0.0036 / -0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.52 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 3.88% |
| daily turnover | 4.3% |
| cost-model cost a year | 3.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.38% / 1.28% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.50 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.53 | 0.29 |
| residual Sharpe after momentum and reversal | 0.62 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.64 |
| rank IC x 100 | 0.35 | 0.70 |
| IC t-stat | 1.32 | 2.11 |
| P&L t-stat, gross, unsmoothed | 1.65 | 0.91 |
| Sharpe, gross, best-net half-life | 0.62 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.62 | **0.62** | 0.08 | -0.04 | 0.00 |
| unsmoothed (h0) | 0.53 | 0.56 | 0.01 | -0.06 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.00 | 0.01 | -0.02 | 0.05 | 0.06 | 0.04 | 0.05 | 0.02 | -0.03 | -0.03 | -0.02 | 0.01 | -0.05 | 0.01 | 0.02 | 0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.37 | 0.53 | 2.62% | 0.94% | 7.4% |
| 2 | 0.39 | 0.53 | 2.80% | 0.73% | 5.8% |
| 5 | 0.40 | 0.53 | 2.87% | 0.65% | 5.2% |
| 10 | 0.45 | 0.57 | 3.23% | 0.61% | 4.8% |
| 20 | 0.44 | 0.56 | 3.19% | 0.58% | 4.6% |
| 40 | 0.51 | 0.62 | 3.70% | 0.55% | 4.4% |
| 60 | 0.52 | 0.62 | 3.88% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.43 | 0.41 | 0.36 | 0.29 | 0.29 | 0.32 | 0.29 | 0.34 | 0.27 | 0.17 | 0.09 | 0.14 | 0.08 | 0.05 | 0.06 | 0.10 | 0.06 | 0.11 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.34 | 0.83 | 0.70 | 0.67 | 0.45 | 0.83 | 0.70 |
| 2013 | 1.31 | 1.25 | 1.15 | 1.55 | 1.36 | 1.25 | 1.15 |
| 2014 | -0.29 | -1.08 | -1.17 | -0.21 | -0.35 | -1.08 | -1.17 |
| 2015 | 1.00 | 1.08 | 0.97 | 0.41 | 0.21 | 1.08 | 0.97 |
| 2016 | -0.23 | -0.10 | -0.22 | -1.09 | -1.25 | -0.10 | -0.22 |
| 2017 | -0.88 | 0.19 | 0.08 | 0.10 | -0.05 | 0.19 | 0.08 |
| 2018 | 0.86 | 0.96 | 0.85 | 0.67 | 0.49 | 0.96 | 0.85 |
| 2019 | 0.93 | 1.18 | 1.09 | 1.86 | 1.71 | 1.18 | 1.09 |
| 2020 | 0.39 | 0.28 | 0.17 | 0.27 | 0.12 | 0.28 | 0.17 |
| 2021 | 0.25 | 1.74 | 1.65 | 1.26 | 1.12 | 1.74 | 1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.62

- Top 1% of name-days: 116% of the gross P&L (13% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 4.36% against 4.67%).
- Against the market: long side 3.38% a year (Sharpe 0.32), short side 1.28% (Sharpe 0.13; positive = its names lagged the market); long share 73%. Raw: long 11.24%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.85% | 0.35 | 0.27 |
| mid | 33% | 1.54% | 0.30 | 0.34 |
| high | 27% | 1.28% | 0.35 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.754% | 16.1% | 695 |
| ARIA@2004-01-02 |  | 0.672% | 14.4% | 887 |
| AERI@2013-10-25 | AERI | 0.477% | 10.2% | 1555 |
| BTAI@2018-03-08 | BTAI | 0.464% | 9.9% | 442 |
| ESPR@2013-06-26 | ESPR | 0.432% | 9.2% | 1074 |
| KPTI@2013-11-06 | KPTI | -0.426% | -9.1% | 1455 |
| DCPH@2017-09-28 | DCPH | -0.425% | -9.1% | 617 |
| TGTX@2013-05-30 | TGTX | 0.417% | 8.9% | 1579 |
| HRTX@2014-01-23 | HRTX | 0.410% | 8.8% | 1379 |
| RARE@2014-01-31 | RARE | 0.408% | 8.7% | 1498 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.03960 | 101.1% | 4.0036% | 8.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01242 | 295.4% | -3.6682% | -7.9% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.04773 | -75.5% | -3.6036% | -7.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.03670 | 70.5% | 2.5889% | 5.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.01305 | 193.5% | -2.5255% | -5.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.02600 | 95.9% | -2.4940% | -5.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.01064 | 230.9% | 2.4568% | 5.3% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.03630 | -66.0% | 2.3952% | 5.1% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.05704 | 40.9% | 2.3321% | 5.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.02576 | 86.9% | 2.2380% | 4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: 109% of the gross P&L (12% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 4.42% against 3.81%).
- Against the market: long side 2.74% a year (Sharpe 0.26), short side 1.00% (Sharpe 0.10; positive = its names lagged the market); long share 73%. Raw: long 10.61%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.76% | 0.41 | 0.23 |
| mid | 10% | 0.37% | 0.07 | 0.33 |
| high | 44% | 1.68% | 0.45 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.639% | 16.8% | 954 |
| OPK@2007-06-13 | OPK | 0.612% | 16.1% | 1310 |
| AXSM@2015-11-19 | AXSM | 0.584% | 15.3% | 695 |
| VNDA@2006-04-12 | VNDA | 0.460% | 12.1% | 1528 |
| SNTA@2007-02-06 | MDGL | -0.452% | -11.9% | 1025 |
| ITCI@2014-01-31 | ITCI | -0.449% | -11.8% | 1463 |
| PBYI@2012-10-19 | PBYI | -0.435% | -11.4% | 299 |
| AKBA@2014-03-20 | AKBA | 0.428% | 11.2% | 136 |
| AERI@2013-10-25 | AERI | 0.424% | 11.1% | 1435 |
| RDUS@2014-06-06 | RDUS | -0.409% | -10.8% | 935 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01542 | 295.4% | -4.5557% | -12.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.03126 | 101.1% | 3.1605% | 8.3% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.03675 | -75.5% | -2.7746% | -7.3% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.04335 | -63.6% | -2.7565% | -7.2% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02906 | 74.1% | 2.1547% | 5.7% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.05103 | 40.9% | 2.0864% | 5.5% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.03673 | 55.4% | -2.0335% | -5.3% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.03103 | 61.9% | 1.9208% | 5.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.02627 | 70.5% | 1.8531% | 4.9% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.02728 | -66.0% | 1.7998% | 4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **78,724**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
