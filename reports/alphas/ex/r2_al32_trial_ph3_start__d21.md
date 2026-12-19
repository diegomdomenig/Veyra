# r2_al32_trial_ph3_start__d21

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + n), held from 21 to 62 sessions after the registration (the event-level drift comes in sessions 22-63).

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.75 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.74 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 164% / 13% / 131% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.72 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | -0.0044 / -0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.53 |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 2.31% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.96% / -0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.42.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.28 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.28 |
| residual Sharpe after momentum and reversal | 0.75 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.54 |
| rank IC x 100 | 0.13 | 1.23 |
| IC t-stat | 0.72 | 3.68 |
| P&L t-stat, gross, unsmoothed | 2.00 | 0.90 |
| Sharpe, gross, best-net half-life | 0.67 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.16 |
| best-net half-life | 60 | 0 |
| style R² | 0.04 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.67 | **0.75** | -0.06 | -0.08 | 0.01 |
| unsmoothed (h0) | 0.64 | 0.73 | -0.09 | -0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.05 | -0.05 | -0.05 | 0.12 | -0.04 | -0.08 | 0.11 | -0.03 | -0.01 | -0.03 | -0.02 | 0.05 | -0.03 | -0.02 | 0.04 | 0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.42 | 0.64 | 2.05% | 0.83% | 6.6% |
| 2 | 0.42 | 0.60 | 2.04% | 0.62% | 4.9% |
| 5 | 0.42 | 0.58 | 2.02% | 0.54% | 4.3% |
| 10 | 0.42 | 0.58 | 2.00% | 0.49% | 3.9% |
| 20 | 0.47 | 0.62 | 2.16% | 0.43% | 3.4% |
| 40 | 0.51 | 0.65 | 2.23% | 0.39% | 3.1% |
| 60 | 0.53 | 0.67 | 2.31% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.11 | 0.09 | 0.09 | 0.08 | 0.06 | 0.06 | 0.02 | 0.06 | 0.06 | 0.04 | -0.02 | -0.03 | -0.07 | -0.06 | -0.01 | -0.02 | 0.00 | -0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.49 | 0.53 | 0.38 | 0.36 | 0.09 | 0.53 | 0.38 |
| 2013 | 0.23 | 0.73 | 0.59 | 0.79 | 0.56 | 0.73 | 0.59 |
| 2014 | -0.50 | -0.04 | -0.18 | 0.41 | 0.19 | -0.04 | -0.18 |
| 2015 | -0.36 | 1.74 | 1.58 | 1.46 | 1.19 | 1.74 | 1.58 |
| 2016 | 0.81 | -0.28 | -0.44 | -0.51 | -0.72 | -0.28 | -0.44 |
| 2017 | 0.14 | -0.15 | -0.30 | -0.30 | -0.53 | -0.15 | -0.30 |
| 2018 | 0.60 | 2.50 | 2.35 | 1.20 | 0.96 | 2.50 | 2.35 |
| 2019 | 0.69 | 1.06 | 0.92 | 0.84 | 0.61 | 1.06 | 0.92 |
| 2020 | -0.31 | -0.71 | -0.83 | -0.29 | -0.48 | -0.71 | -0.83 |
| 2021 | 0.50 | 1.63 | 1.50 | 2.41 | 2.23 | 1.63 | 1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.67

- Top 1% of name-days: 164% of the gross P&L (13% of the absolute contributions); top 10 names: 131%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 2.92% against 2.93%).
- Against the market: long side 2.96% a year (Sharpe 0.40), short side -0.03% (Sharpe -0.00; positive = its names lagged the market); long share 101%. Raw: long 10.82%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.90% | 0.62 | 0.21 |
| mid | 9% | 0.27% | 0.09 | 0.25 |
| high | 26% | 0.76% | 0.27 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.551% | 18.8% | 695 |
| LLY@2004-01-02 | LLY | 0.525% | 17.9% | 2517 |
| GILD@2004-01-02 | GILD | 0.507% | 17.3% | 2517 |
| BTAI@2018-03-08 | BTAI | 0.409% | 14.0% | 442 |
| AMGN@2004-01-02 | AMGN | 0.358% | 12.2% | 2517 |
| ABBVw@2012-12-10 | ABBV | 0.326% | 11.1% | 2035 |
| PFE@2004-01-02 | PFE | 0.319% | 10.9% | 2517 |
| MED@2004-01-02 | MED | 0.314% | 10.7% | 1738 |
| JAZZ@2007-06-01 | JAZZ | 0.271% | 9.3% | 2517 |
| JNJ@2004-01-02 | JNJ | 0.255% | 8.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.02415 | 86.9% | 2.0975% | 7.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00902 | 230.9% | 2.0835% | 7.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.02697 | 70.5% | 1.9030% | 6.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00640 | 295.4% | -1.8919% | -6.5% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.03720 | 36.0% | 1.3404% | 4.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.01407 | 76.3% | 1.0741% | 3.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01411 | 74.1% | 1.0461% | 3.6% |  |
| 2020-08-04 | SRNE@2013-10-25 | SRNE | 0.03325 | 31.4% | 1.0447% | 3.6% |  |
| 2020-08-10 | SRNE@2013-10-25 | SRNE | 0.03376 | 30.5% | 1.0301% | 3.5% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.01600 | -63.6% | -1.0177% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: 175% of the gross P&L (17% of the absolute contributions); top 10 names: 71%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 3.90% against 3.14%).
- Against the market: long side 2.92% a year (Sharpe 0.36), short side 0.18% (Sharpe 0.02; positive = its names lagged the market); long share 94%. Raw: long 10.80%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.01% | 0.32 | 0.19 |
| mid | 12% | 0.38% | 0.11 | 0.25 |
| high | 56% | 1.74% | 0.56 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | 0.462% | 14.7% | 2245 |
| ESPR@2013-06-26 | ESPR | 0.414% | 13.2% | 1762 |
| VRTX@2004-01-02 | VRTX | 0.394% | 12.6% | 2517 |
| PCYC@2004-01-02 |  | 0.376% | 12.0% | 857 |
| LLY@2004-01-02 | LLY | 0.369% | 11.8% | 2517 |
| AVII@2004-01-02 | SRPT | -0.358% | -11.4% | 2328 |
| ITCI@2014-01-31 | ITCI | -0.356% | -11.4% | 1595 |
| ABBVw@2012-12-10 | ABBV | 0.317% | 10.1% | 2035 |
| BTAI@2018-03-08 | BTAI | 0.315% | 10.0% | 442 |
| MNK@2013-07-01 | MNK | 0.287% | 9.2% | 1302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.04537 | -63.6% | -2.8848% | -9.2% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.02903 | -75.5% | -2.1918% | -7.0% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.02603 | 63.2% | 1.6460% | 5.3% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.03998 | 40.9% | 1.6348% | 5.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00552 | 295.4% | -1.6305% | -5.2% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.02595 | 61.9% | 1.6062% | 5.1% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.03209 | 49.0% | 1.5710% | 5.0% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.02264 | 64.9% | 1.4685% | 4.7% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.02062 | -71.0% | -1.4645% | -4.7% |  |
| 2021-08-09 | AXSM@2015-11-19 | AXSM | 0.03079 | -46.5% | -1.4318% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.51 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **78,346**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
