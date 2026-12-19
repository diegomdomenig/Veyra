# r2_an34_pt_against_price__rac

As main plus route (a) items whose headline old target matches the broker's previous target (within 2%), so that gapP dates it (more 2012 items).

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.21 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.32 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 40% / 17% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.45 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.72 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 0.83% |
| daily turnover | 7.4% |
| cost-model cost a year | 5.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.26% / -0.33% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 70% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.41 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.21 | 0.41 |
| residual Sharpe after momentum and reversal | 0.21 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.43 |
| rank IC x 100 | 0.02 | 0.04 |
| IC t-stat | 0.45 | 0.81 |
| P&L t-stat, gross, unsmoothed | 0.72 | 1.15 |
| Sharpe, gross, best-net half-life | 0.27 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.24 |
| best-net half-life | 5 | 0 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.27 | **0.21** | 0.13 | 0.09 | 0.01 |
| unsmoothed (h0) | 0.21 | 0.15 | 0.12 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.01 | 0.07 | 0.00 | 0.01 | -0.02 | 0.09 | -0.06 | 0.05 | -0.03 | -0.03 | -0.03 | -0.01 | -0.03 | 0.02 | 0.02 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.21 | -0.59% | 1.80% | 14.3% |
| 2 | 0.05 | 0.24 | 0.36% | 1.21% | 9.6% |
| 5 | 0.12 | 0.27 | 0.83% | 0.93% | 7.4% |
| 10 | 0.08 | 0.22 | 0.56% | 0.75% | 6.0% |
| 20 | -0.12 | 0.02 | -0.67% | 0.59% | 4.6% |
| 40 | -0.21 | -0.08 | -1.14% | 0.51% | 4.0% |
| 60 | -0.12 | 0.01 | -0.61% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.03 | -0.00 | -0.03 | -0.01 | -0.01 | 0.00 | 0.01 | -0.03 | -0.01 | 0.00 | 0.01 | 0.04 | 0.05 | -0.01 | 0.01 | 0.02 | 0.04 | 0.04 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | -0.59 | -0.84 | -0.04 | -0.47 | -0.59 | -0.84 |
| 2013 | 0.19 | 0.37 | 0.16 | 0.41 | 0.07 | 0.37 | 0.16 |
| 2014 | -0.15 | 0.83 | 0.72 | 0.01 | -0.30 | 0.83 | 0.72 |
| 2015 | -0.07 | -0.32 | -0.43 | -0.22 | -0.44 | -0.32 | -0.43 |
| 2016 | -0.13 | -0.27 | -0.38 | -0.54 | -0.75 | -0.27 | -0.38 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.05 | -0.02 | -0.18 | -0.74 | -0.96 | -0.02 | -0.18 |
| 2019 | -0.18 | -0.19 | -0.44 | -0.25 | -0.66 | -0.19 | -0.44 |
| 2020 | 0.19 | 1.00 | 0.76 | 1.29 | 0.91 | 1.00 | 0.76 |
| 2021 | 0.23 | 1.40 | 1.17 | 1.33 | 1.05 | 1.40 | 1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.27

- Top 1% of name-days: 23% of the gross P&L (40% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 2.06% against 1.94%).
- Against the market: long side 2.26% a year (Sharpe 0.40), short side -0.33% (Sharpe -0.06; positive = its names lagged the market); long share 117%. Raw: long 8.88%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.87% | 0.29 | 0.11 |
| mid | 81% | 1.58% | 0.29 | 0.20 |
| high | -26% | -0.51% | -0.12 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZONA@2004-01-02 | RPRX | 1.045% | 53.8% | 147 |
| FB@2012-05-18 | FB | 0.882% | 45.4% | 1153 |
| AUXL@2004-07-23 |  | 0.705% | 36.3% | 576 |
| TKMR@2010-11-15 | TKMR | -0.583% | -30.0% | 93 |
| AERI@2013-10-25 | AERI | -0.542% | -27.9% | 636 |
| PXD@2004-01-02 | PXD | -0.462% | -23.8% | 1296 |
| SGY@2004-01-02 | SGY | -0.409% | -21.1% | 627 |
| ICPT@2012-10-11 | ICPT | -0.401% | -20.6% | 864 |
| CLR@2007-05-15 | CLR | 0.376% | 19.4% | 1431 |
| GDP@2004-01-02 | GDP | -0.286% | -14.7% | 328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.14474 | 44.9% | 6.4973% | 33.5% |  |
| 2014-10-17 | ZONA@2004-01-02 | RPRX | -0.15004 | -40.0% | 5.9960% | 30.9% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | -0.09268 | 57.2% | -5.3011% | -27.3% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.08210 | 50.0% | -4.1080% | -21.2% |  |
| 2015-10-07 | TTPH@2013-03-20 | TTPH | -0.24766 | 11.5% | -2.8542% | -14.7% |  |
| 2014-09-18 | ZONA@2004-01-02 | RPRX | -0.12417 | -21.7% | 2.6898% | 13.9% |  |
| 2015-09-28 | TTPH@2013-03-20 | TTPH | -0.18680 | -13.3% | 2.4809% | 12.8% |  |
| 2015-10-08 | AERI@2013-10-25 | AERI | 0.20930 | -11.6% | -2.4328% | -12.5% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.08080 | 29.6% | 2.3922% | 12.3% |  |
| 2015-10-07 | AERI@2013-10-25 | AERI | 0.17982 | 12.4% | 2.2359% | 11.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: 47% of the gross P&L (15% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 1.33% against 1.37%).
- Against the market: long side 0.85% a year (Sharpe 0.15), short side 0.52% (Sharpe 0.10; positive = its names lagged the market); long share 62%. Raw: long 7.02%, short -5.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -47% | -0.65% | -0.22 | 0.10 |
| mid | 69% | 0.95% | 0.20 | 0.18 |
| high | 78% | 1.07% | 0.24 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AERI@2013-10-25 | AERI | -0.945% | -68.8% | 133 |
| FB@2012-05-18 | FB | 0.615% | 44.8% | 342 |
| CLR@2007-05-15 | CLR | 0.557% | 40.5% | 195 |
| SGY@2004-01-02 | SGY | -0.430% | -31.3% | 66 |
| TTPH@2013-03-20 | TTPH | 0.415% | 30.2% | 13 |
| RHAT@2004-01-02 | RHT | -0.402% | -29.2% | 360 |
| ZONA@2004-01-02 | RPRX | 0.378% | 27.5% | 16 |
| TLRY@2018-07-19 | TLRY | 0.364% | 26.5% | 102 |
| QSC@2004-01-02 | QCOR | -0.312% | -22.7% | 95 |
| IPOA@2017-09-29 | SPCE | 0.286% | 20.8% | 37 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.06370 | 74.3% | 4.7338% | 34.5% |  |
| 2014-10-17 | ZONA@2004-01-02 | RPRX | -0.11201 | -40.0% | 4.4761% | 32.6% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.07812 | 45.4% | -3.5453% | -25.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.02937 | -89.9% | -2.6397% | -19.2% | yes |
| 2015-09-21 | TTPH@2013-03-20 | TTPH | -0.19205 | -13.5% | 2.5882% | 18.9% |  |
| 2015-09-24 | TTPH@2013-03-20 | TTPH | -0.25874 | -8.6% | 2.2254% | 16.2% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.04338 | 50.0% | -2.1704% | -15.8% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.03406 | 61.9% | 2.1087% | 15.4% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | 0.06314 | 30.5% | 1.9279% | 14.0% |  |
| 2015-09-25 | TTPH@2013-03-20 | TTPH | -0.25871 | -7.3% | 1.8995% | 13.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.02 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **91,989**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
