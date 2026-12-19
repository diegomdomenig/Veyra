# r2_an34_pt_against_price__h63

As main, DECAY over 63 sessions.

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.19 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.24 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 36% / 123% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 2.36 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 8.6% |
| cost-model cost a year | 6.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.77% / -1.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.19 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.13 | 0.10 |
| residual Sharpe after momentum and reversal | 0.19 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.24 |
| rank IC x 100 | 0.12 | 0.08 |
| IC t-stat | 2.36 | 1.62 |
| P&L t-stat, gross, unsmoothed | 0.41 | 0.31 |
| Sharpe, gross, best-net half-life | 0.22 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.06 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.22 | **0.19** | 0.10 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.13 | 0.10 | 0.10 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | 0.08 | -0.00 | 0.00 | -0.01 | 0.06 | -0.02 | 0.04 | -0.02 | -0.05 | -0.02 | 0.01 | -0.02 | 0.03 | 0.02 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.13 | -0.67% | 1.46% | 11.6% |
| 2 | 0.05 | 0.22 | 0.40% | 1.09% | 8.6% |
| 5 | -0.06 | 0.08 | -0.47% | 0.86% | 6.8% |
| 10 | -0.29 | -0.15 | -1.98% | 0.71% | 5.7% |
| 20 | -0.40 | -0.27 | -2.40% | 0.58% | 4.6% |
| 40 | -0.25 | -0.12 | -1.31% | 0.48% | 3.8% |
| 60 | -0.21 | -0.08 | -1.03% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.11 | 0.10 | 0.08 | 0.09 | 0.07 | 0.08 | 0.09 | 0.07 | 0.05 | 0.02 | 0.02 | 0.03 | 0.03 | 0.02 | 0.03 | 0.02 | 0.01 | 0.02 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | -0.96 | -1.14 | -2.02 | -2.28 | -0.96 | -1.14 |
| 2013 | 0.16 | -0.30 | -0.53 | -0.17 | -0.48 | -0.30 | -0.53 |
| 2014 | 0.12 | 1.01 | 0.87 | 1.09 | 0.92 | 1.01 | 0.87 |
| 2015 | 0.07 | -0.08 | -0.25 | -0.31 | -0.51 | -0.08 | -0.25 |
| 2016 | -0.05 | -0.45 | -0.62 | -0.77 | -1.01 | -0.45 | -0.62 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.15 | 0.17 | 0.01 | -0.85 | -1.06 | 0.17 | 0.01 |
| 2019 | -0.04 | -0.02 | -0.26 | 0.13 | -0.19 | -0.02 | -0.26 |
| 2020 | 0.30 | 1.37 | 1.11 | 1.93 | 1.61 | 1.37 | 1.11 |
| 2021 | 0.23 | 1.52 | 1.29 | 1.46 | 1.19 | 1.52 | 1.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.22

- Top 1% of name-days: -14% of the gross P&L (36% of the absolute contributions); top 10 names: 123%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 1.70% against 1.69%).
- Against the market: long side 2.77% a year (Sharpe 0.46), short side -1.09% (Sharpe -0.19; positive = its names lagged the market); long share 165%. Raw: long 9.93%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.69% | 0.22 | 0.11 |
| mid | 121% | 2.03% | 0.38 | 0.22 |
| high | -62% | -1.04% | -0.21 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZONA@2004-01-02 | RPRX | 0.866% | 51.4% | 294 |
| AUXL@2004-07-23 |  | 0.783% | 46.5% | 99 |
| FB@2012-05-18 | FB | 0.769% | 45.6% | 1441 |
| NOI@2004-01-02 | NOV | 0.501% | 29.7% | 474 |
| PLCM@2004-01-02 | PLCM | -0.457% | -27.1% | 442 |
| WLL@2004-01-02 | WLL | -0.430% | -25.5% | 222 |
| CLR@2007-05-15 | CLR | 0.408% | 24.2% | 1046 |
| DGI@2009-05-14 | DGI | -0.374% | -22.2% | 60 |
| MU@2004-01-02 | MU | 0.334% | 19.8% | 1340 |
| SGY@2004-01-02 | SGY | -0.319% | -19.0% | 433 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.16645 | 44.9% | 7.4717% | 44.4% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.07396 | 50.0% | -3.7008% | -22.0% |  |
| 2014-10-17 | ZONA@2004-01-02 | RPRX | -0.07955 | -40.0% | 3.1788% | 18.9% |  |
| 2014-09-18 | ZONA@2004-01-02 | RPRX | -0.13873 | -21.7% | 3.0052% | 17.9% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | -0.04779 | 57.2% | -2.7337% | -16.2% |  |
| 2018-06-29 | VRTX@2004-01-02 | VRTX | -0.16335 | 15.2% | -2.4758% | -14.7% |  |
| 2012-04-05 | PLCM@2004-01-02 | PLCM | 0.12124 | -20.0% | -2.4195% | -14.4% |  |
| 2015-09-28 | TTPH@2013-03-20 | TTPH | -0.17131 | -13.3% | 2.2752% | 13.5% |  |
| 2016-09-28 | WLL@2004-01-02 | WLL | -0.16655 | 13.6% | -2.2576% | -13.4% |  |
| 2016-09-09 | WLL@2004-01-02 | WLL | -0.22460 | -9.2% | 2.0613% | 12.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -131% of the gross P&L (18% of the absolute contributions); top 10 names: 215%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.95% against 0.97%).
- Against the market: long side 2.01% a year (Sharpe 0.34), short side -1.05% (Sharpe -0.19; positive = its names lagged the market); long share 209%. Raw: long 8.93%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.14% | 0.04 | 0.10 |
| mid | 248% | 2.41% | 0.44 | 0.21 |
| high | -162% | -1.57% | -0.35 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZONA@2004-01-02 | RPRX | 0.902% | 93.0% | 63 |
| AUXL@2004-07-23 | AUXL | 0.883% | 91.1% | 63 |
| FB@2012-05-18 | FB | 0.656% | 67.7% | 510 |
| CLR@2007-05-15 | CLR | 0.445% | 45.9% | 238 |
| DGI@2009-05-14 | DGI | -0.443% | -45.7% | 23 |
| PLCM@2004-01-02 | PLCM | -0.438% | -45.2% | 141 |
| MU@2004-01-02 | MU | 0.388% | 40.1% | 586 |
| SGY@2004-01-02 | SGY | -0.342% | -35.2% | 108 |
| GIMO@2013-06-12 | GIMO | 0.340% | 35.1% | 120 |
| AERI@2013-10-25 | AERI | -0.310% | -32.0% | 244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.17938 | 44.9% | 8.0521% | 83.1% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.07041 | 50.0% | -3.5230% | -36.4% |  |
| 2014-09-18 | ZONA@2004-01-02 | RPRX | -0.13658 | -21.7% | 2.9586% | 30.5% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | -0.04882 | 57.2% | -2.7926% | -28.8% |  |
| 2014-10-17 | ZONA@2004-01-02 | RPRX | -0.06931 | -40.0% | 2.7697% | 28.6% |  |
| 2015-04-27 | AERI@2013-10-25 | AERI | -0.16009 | -16.9% | 2.6993% | 27.9% |  |
| 2018-06-29 | VRTX@2004-01-02 | VRTX | -0.16175 | 15.2% | -2.4516% | -25.3% |  |
| 2012-04-05 | PLCM@2004-01-02 | PLCM | 0.12108 | -20.0% | -2.4163% | -24.9% |  |
| 2015-09-28 | TTPH@2013-03-20 | TTPH | -0.18065 | -13.3% | 2.3993% | 24.8% |  |
| 2015-09-21 | TTPH@2013-03-20 | TTPH | -0.17196 | -13.5% | 2.3174% | 23.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.04 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **91,947**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
