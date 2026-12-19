# r2_al32_trial_ph3_start__days

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); every registration day counts; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + n), held 63 sessions.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.66 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.74 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 142% / 13% / 138% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.76 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 86% |
| event IC (scored names only), mean / t-stat | -0.0030 / -0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 2.06% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.79% / -0.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.42 | 0.14 |
| residual Sharpe after momentum and reversal | 0.66 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.41 |
| rank IC x 100 | 0.30 | 1.14 |
| IC t-stat | 1.76 | 3.60 |
| P&L t-stat, gross, unsmoothed | 1.31 | 0.44 |
| Sharpe, gross, best-net half-life | 0.59 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.59 | **0.66** | -0.05 | -0.08 | 0.01 |
| unsmoothed (h0) | 0.42 | 0.49 | -0.07 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.04 | -0.05 | -0.04 | 0.10 | -0.03 | -0.06 | 0.11 | -0.01 | -0.03 | -0.04 | -0.03 | 0.04 | -0.04 | -0.01 | 0.04 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.42 | 1.14% | 0.67% | 5.3% |
| 2 | 0.24 | 0.40 | 1.18% | 0.52% | 4.1% |
| 5 | 0.25 | 0.40 | 1.20% | 0.47% | 3.7% |
| 10 | 0.29 | 0.44 | 1.41% | 0.44% | 3.5% |
| 20 | 0.38 | 0.52 | 1.76% | 0.41% | 3.2% |
| 40 | 0.42 | 0.56 | 1.92% | 0.38% | 3.0% |
| 60 | 0.46 | 0.59 | 2.06% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.32 | 0.30 | 0.32 | 0.32 | 0.29 | 0.28 | 0.25 | 0.24 | 0.25 | 0.20 | 0.15 | 0.18 | 0.15 | 0.16 | 0.17 | 0.18 | 0.16 | 0.17 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 0.76 | 0.62 | 0.92 | 0.70 | 0.76 | 0.62 |
| 2013 | 0.56 | 1.16 | 1.03 | 1.23 | 1.03 | 1.16 | 1.03 |
| 2014 | -0.05 | -0.08 | -0.21 | 0.30 | 0.12 | -0.08 | -0.21 |
| 2015 | -0.33 | 1.61 | 1.45 | 0.05 | -0.19 | 1.61 | 1.45 |
| 2016 | 0.64 | -0.61 | -0.77 | -1.30 | -1.49 | -0.61 | -0.77 |
| 2017 | -0.32 | -0.55 | -0.70 | -0.41 | -0.58 | -0.55 | -0.70 |
| 2018 | 0.74 | 2.27 | 2.13 | 1.16 | 0.96 | 2.27 | 2.13 |
| 2019 | 0.92 | 1.21 | 1.08 | 1.60 | 1.43 | 1.21 | 1.08 |
| 2020 | -0.28 | -0.79 | -0.91 | -0.42 | -0.60 | -0.79 | -0.91 |
| 2021 | 0.71 | 1.21 | 1.09 | 0.97 | 0.81 | 1.21 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.59

- Top 1% of name-days: 142% of the gross P&L (13% of the absolute contributions); top 10 names: 138%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 2.98% against 2.67%).
- Against the market: long side 2.79% a year (Sharpe 0.36), short side -0.12% (Sharpe -0.02; positive = its names lagged the market); long share 105%. Raw: long 10.66%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 1.36% | 0.44 | 0.22 |
| mid | 10% | 0.28% | 0.09 | 0.26 |
| high | 38% | 1.03% | 0.38 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.650% | 24.3% | 695 |
| LLY@2004-01-02 | LLY | 0.410% | 15.4% | 2517 |
| GILD@2004-01-02 | GILD | 0.405% | 15.2% | 2517 |
| PCYC@2004-01-02 |  | 0.366% | 13.7% | 857 |
| BTAI@2018-03-08 | BTAI | 0.355% | 13.3% | 442 |
| ESPR@2013-06-26 | ESPR | 0.322% | 12.1% | 1762 |
| JAZZ@2007-06-01 | JAZZ | 0.317% | 11.9% | 2517 |
| AMGN@2004-01-02 | AMGN | 0.287% | 10.7% | 2517 |
| ABBVw@2012-12-10 | ABBV | 0.285% | 10.7% | 2035 |
| MED@2004-01-02 | MED | 0.284% | 10.6% | 1738 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00727 | 295.4% | -2.1472% | -8.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.02900 | 70.5% | 2.0457% | 7.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00859 | 230.9% | 1.9844% | 7.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.01827 | 86.9% | 1.5873% | 6.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00642 | 199.7% | -1.2832% | -4.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00453 | 281.1% | -1.2730% | -4.8% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01655 | 74.1% | 1.2274% | 4.6% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.01845 | -63.6% | -1.1734% | -4.4% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.02859 | 36.0% | 1.0301% | 3.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00968 | 97.6% | 0.9451% | 3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: 199% of the gross P&L (16% of the absolute contributions); top 10 names: 123%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 2.84% against 2.06%).
- Against the market: long side 2.00% a year (Sharpe 0.24), short side 0.03% (Sharpe 0.00; positive = its names lagged the market); long share 99%. Raw: long 9.87%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 1.04% | 0.33 | 0.21 |
| mid | 1% | 0.02% | 0.00 | 0.28 |
| high | 49% | 1.00% | 0.35 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.530% | 25.8% | 1762 |
| PCYC@2004-01-02 |  | 0.517% | 25.1% | 857 |
| AXSM@2015-11-19 | AXSM | 0.474% | 23.0% | 695 |
| VNDA@2006-04-12 | VNDA | 0.372% | 18.1% | 2098 |
| LLY@2004-01-02 | LLY | 0.327% | 15.9% | 2517 |
| REGN@2004-01-02 | REGN | 0.326% | 15.9% | 2517 |
| RDUS@2014-06-06 | RDUS | -0.296% | -14.4% | 1660 |
| MYL@2004-01-02 |  | -0.283% | -13.8% | 2244 |
| BTAI@2018-03-08 | BTAI | 0.281% | 13.6% | 442 |
| AKBA@2014-03-20 | AKBA | 0.278% | 13.5% | 168 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.02380 | 101.1% | 2.4062% | 11.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00698 | 295.4% | -2.0634% | -10.0% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.03010 | -63.6% | -1.9141% | -9.3% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02245 | 74.1% | 1.6643% | 8.1% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.02128 | -75.5% | -1.6068% | -7.8% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.02200 | 70.5% | 1.5520% | 7.6% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.02419 | 61.9% | 1.4973% | 7.3% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.02289 | 63.2% | 1.4473% | 7.0% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.01839 | -71.0% | -1.3058% | -6.4% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.03142 | 40.9% | 1.2847% | 6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.54 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **78,388**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
