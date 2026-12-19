# r2_al32_trial_ph3_start__ls_d42

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + n), held from 42 to 104 sessions after the registration; control group: E_drug names with a Phase 3 registration in the trailing 1,008 sessions only.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.73 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.65 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 106% / 13% / 43% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.62 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 72% |
| event IC (scored names only), mean / t-stat | -0.0058 / -0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.17 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.60 |
| Sharpe, net, traded one session later | 0.59 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 3.94% |
| daily turnover | 3.7% |
| cost-model cost a year | 2.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.68% / 1.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.47 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.63 | 0.42 |
| residual Sharpe after momentum and reversal | 0.73 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.49 |
| rank IC x 100 | 0.13 | 0.78 |
| IC t-stat | 0.62 | 2.69 |
| P&L t-stat, gross, unsmoothed | 2.17 | 1.37 |
| Sharpe, gross, best-net half-life | 0.71 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 | 0.39 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.71 | **0.73** | 0.04 | -0.06 | 0.00 |
| unsmoothed (h0) | 0.63 | 0.67 | -0.01 | -0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.02 | 0.01 | 0.02 | 0.01 | 0.02 | 0.07 | 0.01 | -0.01 | -0.06 | -0.06 | 0.01 | -0.08 | 0.00 | 0.02 | 0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.47 | 0.63 | 3.15% | 0.85% | 6.7% |
| 2 | 0.47 | 0.61 | 3.16% | 0.65% | 5.2% |
| 5 | 0.42 | 0.55 | 2.79% | 0.58% | 4.6% |
| 10 | 0.42 | 0.53 | 2.73% | 0.54% | 4.3% |
| 20 | 0.50 | 0.62 | 3.29% | 0.50% | 4.0% |
| 40 | 0.60 | 0.71 | 3.94% | 0.47% | 3.7% |
| 60 | 0.58 | 0.68 | 3.83% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.18 | 0.18 | 0.17 | 0.13 | 0.03 | 0.07 | 0.02 | 0.04 | 0.09 | 0.03 | 0.05 | 0.03 | -0.07 | -0.06 | -0.03 | -0.02 | 0.00 | 0.08 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.71 | 0.15 | 0.04 | 0.13 | -0.02 | 0.15 | 0.04 |
| 2013 | 0.87 | 1.36 | 1.26 | 0.80 | 0.63 | 1.36 | 1.26 |
| 2014 | -0.54 | -1.20 | -1.31 | -1.20 | -1.37 | -1.20 | -1.31 |
| 2015 | 0.17 | 1.76 | 1.66 | 1.88 | 1.72 | 1.76 | 1.66 |
| 2016 | 0.77 | 0.74 | 0.60 | 0.43 | 0.27 | 0.74 | 0.60 |
| 2017 | -0.96 | 0.03 | -0.11 | -0.92 | -1.10 | 0.03 | -0.11 |
| 2018 | 0.43 | 2.33 | 2.21 | 2.15 | 1.97 | 2.33 | 2.21 |
| 2019 | 0.20 | 0.29 | 0.18 | 0.94 | 0.76 | 0.29 | 0.18 |
| 2020 | -0.72 | 0.36 | 0.28 | -0.18 | -0.34 | 0.36 | 0.28 |
| 2021 | 0.40 | 1.20 | 1.10 | 2.03 | 1.88 | 1.20 | 1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.71

- Top 1% of name-days: 106% of the gross P&L (13% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 3.58% against 4.66%).
- Against the market: long side 3.68% a year (Sharpe 0.37), short side 1.01% (Sharpe 0.11; positive = its names lagged the market); long share 78%. Raw: long 11.52%, short -6.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 2.41% | 0.51 | 0.23 |
| mid | 17% | 0.80% | 0.18 | 0.31 |
| high | 31% | 1.45% | 0.44 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.591% | 12.7% | 1595 |
| JAZZ@2007-06-01 | JAZZ | 0.547% | 11.7% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.512% | 11.0% | 695 |
| GILD@2004-01-02 | GILD | 0.472% | 10.1% | 2517 |
| SGEN@2004-01-02 | SGEN | -0.450% | -9.7% | 2517 |
| ACAD@2004-05-27 | ACAD | -0.421% | -9.0% | 1744 |
| MGNX@2013-10-10 | MGNX | 0.402% | 8.6% | 1632 |
| HRTX@2014-01-23 | HRTX | 0.370% | 7.9% | 1616 |
| PCRX@2011-02-03 | PCRX | 0.349% | 7.5% | 2347 |
| MDV@2006-03-15 | MDVN | -0.347% | -7.4% | 708 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.02029 | 230.9% | 4.6852% | 10.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.05124 | 86.9% | 4.4506% | 9.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.04552 | 76.3% | 3.4750% | 7.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.02762 | 97.6% | 2.6965% | 5.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00901 | 295.4% | -2.6631% | -5.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.03666 | 70.5% | 2.5862% | 5.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01888 | 121.7% | 2.2970% | 4.9% |  |
| 2013-12-23 | TSRO@2012-06-28 | TSRO | 0.07627 | -24.7% | -1.8875% | -4.1% |  |
| 2018-08-29 | GKOS@2015-06-25 | GKOS | 0.04430 | 40.3% | 1.7860% | 3.8% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.02231 | -73.5% | -1.6401% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.63

- Top 1% of name-days: 129% of the gross P&L (13% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 3.70% against 4.25%).
- Against the market: long side 3.52% a year (Sharpe 0.35), short side 0.67% (Sharpe 0.07; positive = its names lagged the market); long share 84%. Raw: long 11.40%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 2.72% | 0.63 | 0.22 |
| mid | 24% | 1.00% | 0.22 | 0.31 |
| high | 12% | 0.52% | 0.14 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGEN@2004-01-02 | SGEN | -0.549% | -12.9% | 2471 |
| EXEL@2004-01-02 | EXEL | -0.448% | -10.5% | 1361 |
| PCRX@2011-02-03 | PCRX | 0.445% | 10.5% | 2347 |
| VIR@2019-10-11 | VIR | 0.433% | 10.2% | 315 |
| NKTR@2004-01-02 | NKTR | -0.399% | -9.4% | 2517 |
| SRNE@2013-10-25 | SRNE | 0.389% | 9.2% | 379 |
| JAZZ@2007-06-01 | JAZZ | 0.367% | 8.6% | 2517 |
| PCYC@2004-01-02 |  | 0.367% | 8.6% | 783 |
| AXSM@2015-11-19 | AXSM | 0.359% | 8.4% | 695 |
| MRNA@2018-12-07 | MRNA | 0.358% | 8.4% | 370 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.04114 | 97.6% | 4.0163% | 9.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.03983 | 86.9% | 3.4597% | 8.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.03944 | 76.3% | 3.0111% | 7.1% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.03287 | 77.5% | -2.5488% | -6.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.03528 | 70.5% | 2.4891% | 5.9% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.03732 | -63.6% | -2.3731% | -5.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00773 | 295.4% | -2.2847% | -5.4% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02554 | 74.1% | 1.8935% | 4.5% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.04556 | 40.9% | 1.8628% | 4.4% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.02465 | 74.3% | 1.8321% | 4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **78,682**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
