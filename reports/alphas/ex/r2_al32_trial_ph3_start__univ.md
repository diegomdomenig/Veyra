# r2_al32_trial_ph3_start__univ

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + n), held 63 sessions; the whole universe as the zero-score control group.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.47 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 287% / 31% / 223% |
| rank IC (1 session ahead), mean | -0.0041 |
| IC information ratio, annualised | -0.56 |
| IC t-stat (Newey-West, 10 lags) | -1.89 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0062 / -0.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 2.4% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.54% / -0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.21 | 0.07 |
| residual Sharpe after momentum and reversal | 0.47 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.27 |
| rank IC x 100 | -0.41 | 0.27 |
| IC t-stat | -1.89 | 1.82 |
| P&L t-stat, gross, unsmoothed | 0.65 | 0.22 |
| Sharpe, gross, best-net half-life | 0.38 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.38 | **0.47** | -0.04 | -0.07 | 0.01 |
| unsmoothed (h0) | 0.21 | 0.28 | -0.07 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.07 | 0.00 | -0.12 | 0.23 | -0.05 | -0.09 | 0.10 | -0.00 | -0.08 | -0.06 | -0.10 | -0.01 | -0.14 | 0.02 | 0.11 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.21 | -0.05% | 0.52% | 4.2% |
| 2 | -0.00 | 0.19 | -0.01% | 0.41% | 3.3% |
| 5 | 0.01 | 0.20 | 0.03% | 0.38% | 3.0% |
| 10 | 0.06 | 0.25 | 0.20% | 0.36% | 2.8% |
| 20 | 0.13 | 0.31 | 0.40% | 0.34% | 2.7% |
| 40 | 0.18 | 0.37 | 0.55% | 0.32% | 2.5% |
| 60 | 0.20 | 0.38 | 0.61% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.41 | -0.40 | -0.42 | -0.42 | -0.43 | -0.45 | -0.44 | -0.44 | -0.42 | -0.41 | -0.43 | -0.46 | -0.46 | -0.47 | -0.47 | -0.48 | -0.49 | -0.49 | -0.48 | -0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.70 | 0.17 | -0.05 | 0.12 | -0.16 | 0.17 | -0.05 |
| 2013 | 0.07 | 1.90 | 1.71 | 1.59 | 1.35 | 1.90 | 1.71 |
| 2014 | -1.29 | 0.48 | 0.28 | 0.79 | 0.55 | 0.48 | 0.28 |
| 2015 | -0.67 | 1.57 | 1.36 | 0.15 | -0.14 | 1.57 | 1.36 |
| 2016 | 0.69 | -1.19 | -1.36 | -1.91 | -2.12 | -1.19 | -1.36 |
| 2017 | -0.97 | -1.51 | -1.70 | -1.17 | -1.40 | -1.51 | -1.70 |
| 2018 | -0.21 | 1.84 | 1.64 | 1.00 | 0.77 | 1.84 | 1.64 |
| 2019 | -0.26 | 0.06 | -0.12 | 0.88 | 0.67 | 0.06 | -0.12 |
| 2020 | -0.58 | -0.11 | -0.29 | -0.12 | -0.34 | -0.11 | -0.29 |
| 2021 | -0.17 | 1.28 | 1.12 | 1.07 | 0.89 | 1.28 | 1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.38

- Top 1% of name-days: 287% of the gross P&L (31% of the absolute contributions); top 10 names: 223%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.33% against 1.16%).
- Against the market: long side 1.54% a year (Sharpe 0.34), short side -0.36% (Sharpe -0.11; positive = its names lagged the market); long share 131%. Raw: long 9.40%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 100% | 1.16% | 0.56 | 0.28 |
| mid | -30% | -0.35% | -0.22 | 0.24 |
| high | 30% | 0.35% | 0.13 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LLY@2004-01-02 | LLY | 0.359% | 30.8% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.345% | 29.6% | 695 |
| GILD@2004-01-02 | GILD | 0.300% | 25.7% | 2517 |
| AMGN@2004-01-02 | AMGN | 0.258% | 22.1% | 2517 |
| ABBVw@2012-12-10 | ABBV | 0.248% | 21.3% | 2035 |
| REGN@2004-01-02 | REGN | 0.243% | 20.9% | 2517 |
| PFE@2004-01-02 | PFE | 0.228% | 19.6% | 2517 |
| PCYC@2004-01-02 |  | 0.209% | 18.0% | 857 |
| CELG@2004-01-02 |  | 0.205% | 17.6% | 1992 |
| JNJ@2004-01-02 | JNJ | 0.204% | 17.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.01555 | 70.5% | 1.0973% | 9.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00352 | 230.9% | 0.8124% | 7.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00911 | 86.9% | 0.7914% | 6.8% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.01053 | -63.6% | -0.6699% | -5.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00218 | 295.4% | -0.6442% | -5.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00805 | 74.1% | 0.5965% | 5.1% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.00957 | 61.9% | 0.5925% | 5.1% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.01639 | 36.0% | 0.5905% | 5.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00201 | 281.1% | -0.5658% | -4.9% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00838 | 63.2% | 0.5298% | 4.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: 442% of the gross P&L (37% of the absolute contributions); top 10 names: 364%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.19% against 0.72%).
- Against the market: long side 0.94% a year (Sharpe 0.18), short side -0.22% (Sharpe -0.06; positive = its names lagged the market); long share 131%. Raw: long 8.80%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 114% | 0.82% | 0.35 | 0.28 |
| mid | -77% | -0.55% | -0.26 | 0.25 |
| high | 63% | 0.45% | 0.16 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LLY@2004-01-02 | LLY | 0.323% | 44.6% | 2517 |
| REGN@2004-01-02 | REGN | 0.302% | 41.8% | 2517 |
| PCYC@2004-01-02 |  | 0.302% | 41.7% | 857 |
| AXSM@2015-11-19 | AXSM | 0.284% | 39.3% | 695 |
| ESPR@2013-06-26 | ESPR | 0.280% | 38.7% | 1762 |
| VRTX@2004-01-02 | VRTX | 0.253% | 35.0% | 2517 |
| ABBVw@2012-12-10 | ABBV | 0.250% | 34.5% | 2035 |
| GILD@2004-01-02 | GILD | 0.245% | 33.8% | 2517 |
| PFE@2004-01-02 | PFE | 0.199% | 27.5% | 2517 |
| CELG@2004-01-02 |  | 0.195% | 27.0% | 1992 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.01470 | 101.1% | 1.4866% | 20.6% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.01837 | -63.6% | -1.1683% | -16.2% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.01692 | 63.2% | 1.0698% | 14.8% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.01652 | 61.9% | 1.0226% | 14.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.01423 | 70.5% | 1.0041% | 13.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.01069 | -89.9% | -0.9611% | -13.3% | yes |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.01256 | -75.5% | -0.9482% | -13.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01249 | 74.1% | 0.9261% | 12.8% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.01405 | 64.9% | 0.9116% | 12.6% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.01093 | -71.0% | -0.7763% | -10.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.23 | -0.32 |

## Trials

Trials in this window, every evaluation counted: **79,403**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
