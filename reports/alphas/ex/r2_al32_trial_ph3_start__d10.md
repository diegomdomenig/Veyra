# r2_al32_trial_ph3_start__d10

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + n), held from 10 to 62 sessions after the registration.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.71 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.76 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 147% / 14% / 128% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.30 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | -0.0033 / -0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 2.26% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.96% / -0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.60.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.24 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.41 | 0.14 |
| residual Sharpe after momentum and reversal | 0.71 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.43 |
| rank IC x 100 | 0.23 | 1.15 |
| IC t-stat | 1.30 | 3.58 |
| P&L t-stat, gross, unsmoothed | 1.24 | 0.44 |
| Sharpe, gross, best-net half-life | 0.64 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.15 |
| best-net half-life | 60 | 20 |
| style R² | 0.04 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.64 | **0.71** | -0.06 | -0.08 | 0.01 |
| unsmoothed (h0) | 0.41 | 0.47 | -0.07 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | -0.05 | -0.05 | 0.11 | -0.03 | -0.07 | 0.11 | -0.02 | -0.02 | -0.04 | -0.02 | 0.04 | -0.03 | -0.01 | 0.04 | 0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.21 | 0.41 | 1.03% | 0.74% | 5.8% |
| 2 | 0.28 | 0.45 | 1.40% | 0.56% | 4.4% |
| 5 | 0.34 | 0.49 | 1.64% | 0.50% | 4.0% |
| 10 | 0.38 | 0.52 | 1.81% | 0.46% | 3.6% |
| 20 | 0.44 | 0.59 | 2.06% | 0.42% | 3.3% |
| 40 | 0.48 | 0.62 | 2.16% | 0.38% | 3.0% |
| 60 | 0.50 | 0.64 | 2.26% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.24 | 0.26 | 0.25 | 0.27 | 0.25 | 0.22 | 0.18 | 0.18 | 0.20 | 0.15 | 0.10 | 0.10 | 0.05 | 0.03 | 0.05 | 0.06 | 0.04 | 0.04 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.60 | 0.46 | 0.62 | 0.38 | 0.60 | 0.46 |
| 2013 | 0.47 | 1.02 | 0.88 | 1.03 | 0.81 | 1.02 | 0.88 |
| 2014 | -0.31 | -0.09 | -0.22 | -0.10 | -0.29 | -0.09 | -0.22 |
| 2015 | -0.29 | 1.77 | 1.61 | 0.64 | 0.39 | 1.77 | 1.61 |
| 2016 | 0.70 | -0.51 | -0.67 | -1.11 | -1.31 | -0.51 | -0.67 |
| 2017 | -0.03 | -0.41 | -0.55 | -0.31 | -0.50 | -0.41 | -0.55 |
| 2018 | 0.48 | 2.40 | 2.26 | 1.04 | 0.83 | 2.40 | 2.26 |
| 2019 | 0.75 | 1.08 | 0.94 | 1.01 | 0.81 | 1.08 | 0.94 |
| 2020 | -0.24 | -0.70 | -0.82 | -0.33 | -0.51 | -0.70 | -0.82 |
| 2021 | 0.68 | 1.46 | 1.33 | 1.61 | 1.45 | 1.46 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.64

- Top 1% of name-days: 147% of the gross P&L (14% of the absolute contributions); top 10 names: 128%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 3.06% against 2.87%).
- Against the market: long side 2.96% a year (Sharpe 0.39), short side -0.09% (Sharpe -0.01; positive = its names lagged the market); long share 103%. Raw: long 10.83%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 1.62% | 0.52 | 0.22 |
| mid | 9% | 0.26% | 0.09 | 0.26 |
| high | 34% | 0.99% | 0.36 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.601% | 21.0% | 695 |
| LLY@2004-01-02 | LLY | 0.447% | 15.6% | 2517 |
| GILD@2004-01-02 | GILD | 0.446% | 15.5% | 2517 |
| BTAI@2018-03-08 | BTAI | 0.373% | 13.0% | 442 |
| AMGN@2004-01-02 | AMGN | 0.321% | 11.2% | 2517 |
| PCYC@2004-01-02 |  | 0.310% | 10.8% | 857 |
| JAZZ@2007-06-01 | JAZZ | 0.303% | 10.6% | 2517 |
| ABBVw@2012-12-10 | ABBV | 0.299% | 10.4% | 2035 |
| MED@2004-01-02 | MED | 0.295% | 10.3% | 1738 |
| ESPR@2013-06-26 | ESPR | 0.286% | 10.0% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.02975 | 70.5% | 2.0986% | 7.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00883 | 230.9% | 2.0391% | 7.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00678 | 295.4% | -2.0026% | -7.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.02060 | 86.9% | 1.7892% | 6.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00484 | 281.1% | -1.3601% | -4.7% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.03196 | 36.0% | 1.1515% | 4.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01521 | 74.1% | 1.1277% | 3.9% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.01765 | -63.6% | -1.1223% | -3.9% |  |
| 2018-11-06 | ASTM@2004-01-02 | VCEL | 0.02206 | 44.3% | 0.9770% | 3.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00487 | 199.7% | -0.9732% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: 234% of the gross P&L (16% of the absolute contributions); top 10 names: 86%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 2.79% against 2.01%).
- Against the market: long side 2.05% a year (Sharpe 0.25), short side -0.07% (Sharpe -0.01; positive = its names lagged the market); long share 103%. Raw: long 9.92%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.38% | 0.12 | 0.20 |
| mid | 1% | 0.02% | 0.00 | 0.27 |
| high | 80% | 1.62% | 0.54 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.504% | 25.0% | 695 |
| ESPR@2013-06-26 | ESPR | 0.484% | 24.0% | 1762 |
| PCYC@2004-01-02 |  | 0.422% | 20.9% | 857 |
| ACAD@2004-05-27 | ACAD | 0.391% | 19.4% | 2245 |
| RDUS@2014-06-06 | RDUS | -0.360% | -17.9% | 1660 |
| LLY@2004-01-02 | LLY | 0.325% | 16.1% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.312% | -15.5% | 1595 |
| AVII@2004-01-02 | SRPT | -0.296% | -14.7% | 2328 |
| BTAI@2018-03-08 | BTAI | 0.288% | 14.3% | 442 |
| ABBVw@2012-12-10 | ABBV | 0.281% | 13.9% | 2035 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.03878 | -63.6% | -2.4659% | -12.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00708 | 295.4% | -2.0921% | -10.4% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.02517 | -75.5% | -1.9002% | -9.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.02465 | 70.5% | 1.7391% | 8.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02154 | 74.1% | 1.5973% | 7.9% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.02476 | 61.9% | 1.5330% | 7.6% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.02316 | 63.2% | 1.4643% | 7.3% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.02072 | 64.9% | 1.3439% | 6.7% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.01878 | -71.0% | -1.3338% | -6.6% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.02660 | 49.0% | 1.3022% | 6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.51 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **34,876**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
