# r2_al32_trial_ph3_start__pure3

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; pure Phase 3 trials only (Phase 2/3 dropped), x = 1 / (1 + n), held 63 sessions.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.72 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.83 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 141% / 14% / 129% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.61 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.52 |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 2.34% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.88% / 0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.62.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.25 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.55 | 0.23 |
| residual Sharpe after momentum and reversal | 0.72 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.45 |
| rank IC x 100 | 0.28 | 1.20 |
| IC t-stat | 1.61 | 3.70 |
| P&L t-stat, gross, unsmoothed | 1.73 | 0.73 |
| Sharpe, gross, best-net half-life | 0.65 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.16 |
| best-net half-life | 60 | 20 |
| style R² | 0.04 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.65 | **0.72** | -0.06 | -0.07 | 0.01 |
| unsmoothed (h0) | 0.55 | 0.62 | -0.09 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | -0.06 | -0.03 | 0.10 | -0.04 | -0.07 | 0.09 | -0.02 | -0.03 | -0.03 | -0.02 | 0.05 | -0.04 | -0.03 | 0.04 | 0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 0.55 | 1.82% | 0.67% | 5.3% |
| 2 | 0.37 | 0.53 | 1.84% | 0.52% | 4.1% |
| 5 | 0.36 | 0.51 | 1.78% | 0.47% | 3.7% |
| 10 | 0.39 | 0.53 | 1.88% | 0.44% | 3.5% |
| 20 | 0.45 | 0.59 | 2.12% | 0.41% | 3.2% |
| 40 | 0.49 | 0.62 | 2.23% | 0.37% | 3.0% |
| 60 | 0.52 | 0.65 | 2.34% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.29 | 0.26 | 0.29 | 0.31 | 0.26 | 0.24 | 0.20 | 0.18 | 0.20 | 0.17 | 0.14 | 0.14 | 0.11 | 0.10 | 0.13 | 0.13 | 0.12 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 0.79 | 0.65 | 0.84 | 0.61 | 0.79 | 0.65 |
| 2013 | 0.44 | 0.58 | 0.45 | 0.83 | 0.63 | 0.58 | 0.45 |
| 2014 | -0.06 | -0.16 | -0.29 | 0.25 | 0.07 | -0.16 | -0.29 |
| 2015 | -0.32 | 1.89 | 1.74 | 0.32 | 0.08 | 1.89 | 1.74 |
| 2016 | 0.77 | -0.17 | -0.33 | -1.06 | -1.25 | -0.17 | -0.33 |
| 2017 | -0.41 | -0.16 | -0.31 | -0.37 | -0.55 | -0.16 | -0.31 |
| 2018 | 0.65 | 2.28 | 2.14 | 1.05 | 0.86 | 2.28 | 2.14 |
| 2019 | 0.93 | 1.33 | 1.21 | 1.99 | 1.84 | 1.33 | 1.21 |
| 2020 | -0.22 | -0.81 | -0.93 | -0.03 | -0.21 | -0.81 | -0.93 |
| 2021 | 0.70 | 1.21 | 1.08 | 1.32 | 1.17 | 1.21 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.65

- Top 1% of name-days: 141% of the gross P&L (14% of the absolute contributions); top 10 names: 129%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 3.36% against 2.95%).
- Against the market: long side 2.88% a year (Sharpe 0.38), short side 0.06% (Sharpe 0.01; positive = its names lagged the market); long share 98%. Raw: long 10.75%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.38% | 0.46 | 0.22 |
| mid | 15% | 0.44% | 0.14 | 0.26 |
| high | 39% | 1.14% | 0.41 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.703% | 23.8% | 695 |
| GILD@2004-01-02 | GILD | 0.440% | 14.9% | 2517 |
| LLY@2004-01-02 | LLY | 0.429% | 14.5% | 2517 |
| PCYC@2004-01-02 |  | 0.377% | 12.8% | 857 |
| BTAI@2018-03-08 | BTAI | 0.360% | 12.2% | 442 |
| ESPR@2013-06-26 | ESPR | 0.318% | 10.8% | 1762 |
| AMGN@2004-01-02 | AMGN | 0.306% | 10.4% | 2517 |
| JAZZ@2007-06-01 | JAZZ | 0.304% | 10.3% | 2517 |
| ABBVw@2012-12-10 | ABBV | 0.291% | 9.9% | 2035 |
| REGN@2004-01-02 | REGN | 0.288% | 9.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.03134 | 70.5% | 2.2110% | 7.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00677 | 295.4% | -1.9998% | -6.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.01893 | 86.9% | 1.6446% | 5.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00466 | 281.1% | -1.3090% | -4.4% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.02021 | -63.6% | -1.2850% | -4.4% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01684 | 74.1% | 1.2487% | 4.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.01114 | 97.6% | 1.0875% | 3.7% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.02869 | 36.0% | 1.0338% | 3.5% |  |
| 2018-05-23 | CARA@2014-01-31 | CARA | 0.02303 | 42.8% | 0.9847% | 3.3% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.01494 | 64.9% | 0.9693% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: 165% of the gross P&L (16% of the absolute contributions); top 10 names: 116%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 3.43% against 2.74%).
- Against the market: long side 2.57% a year (Sharpe 0.31), short side 0.14% (Sharpe 0.02; positive = its names lagged the market); long share 95%. Raw: long 10.44%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 1.42% | 0.44 | 0.20 |
| mid | 20% | 0.54% | 0.15 | 0.27 |
| high | 28% | 0.78% | 0.27 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.542% | 19.8% | 1762 |
| PCYC@2004-01-02 |  | 0.516% | 18.9% | 857 |
| AXSM@2015-11-19 | AXSM | 0.514% | 18.8% | 695 |
| VNDA@2006-04-12 | VNDA | 0.365% | 13.3% | 2098 |
| LLY@2004-01-02 | LLY | 0.330% | 12.1% | 2517 |
| REGN@2004-01-02 | REGN | 0.314% | 11.5% | 2517 |
| MNK@2013-07-01 | MNK | 0.313% | 11.4% | 1302 |
| MYL@2004-01-02 |  | -0.288% | -10.5% | 2244 |
| AKBA@2014-03-20 | AKBA | 0.281% | 10.3% | 168 |
| OPK@2007-06-13 | OPK | 0.279% | 10.2% | 1321 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.02585 | 101.1% | 2.6135% | 9.6% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.03007 | -63.6% | -1.9123% | -7.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00625 | 295.4% | -1.8477% | -6.8% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.02448 | 70.5% | 1.7270% | 6.3% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.02280 | -75.5% | -1.7212% | -6.3% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02277 | 74.1% | 1.6886% | 6.2% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.02459 | 63.2% | 1.5549% | 5.7% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.02074 | -71.0% | -1.4727% | -5.4% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.02270 | 64.9% | 1.4727% | 5.4% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.02346 | 61.9% | 1.4523% | 5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.63 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **79,263**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
