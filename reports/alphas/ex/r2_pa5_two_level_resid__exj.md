# r2_pa5_two_level_resid__exj

PA5 with no position for 5 sessions after a JUMP day ([exJ]).

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.20** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.05 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.26 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 12% / 5% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.55 |
| IC t-stat (Newey-West, 10 lags) | -1.36 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0013 / -1.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.20 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 13.0% |
| cost-model cost a year | 3.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / 0.77% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.20 | 0.98 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.96 | 0.87 |
| residual Sharpe after momentum and reversal | 1.05 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 1.02 |
| rank IC x 100 | -0.12 | -0.12 |
| IC t-stat | -1.36 | -1.16 |
| P&L t-stat, gross, unsmoothed | 2.20 | 1.92 |
| Sharpe, gross, best-net half-life | 0.91 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.11 |
| best-net half-life | 20 | 20 |
| style R² | 0.54 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.20 | **1.05** | -0.09 | 0.38 | 0.50 |
| unsmoothed (h0) | 0.96 | 0.57 | -0.01 | 0.43 | 0.64 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.33 | -0.02 | -0.11 | 0.07 | 0.23 | -0.43 | -0.47 | -0.11 | -0.29 | 0.19 | 0.29 | 0.19 | 0.21 | -0.06 | 0.54 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.95 | 0.96 | -5.92% | 7.59% | 60.2% |
| 2 | -1.07 | 1.11 | -2.19% | 4.22% | 33.5% |
| 5 | -0.36 | 1.20 | -0.75% | 3.00% | 23.8% |
| 10 | -0.04 | 1.13 | -0.09% | 2.24% | 17.8% |
| 20 | 0.05 | 0.91 | 0.11% | 1.64% | 13.0% |
| 40 | 0.02 | 0.65 | 0.05% | 1.19% | 9.5% |
| 60 | 0.00 | 0.52 | 0.00% | 0.99% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.10 | -0.04 | -0.04 | -0.04 | -0.05 | 0.01 | 0.04 | 0.06 | 0.12 | 0.12 | 0.07 | 0.06 | 0.03 | -0.04 | -0.06 | -0.15 | -0.25 | -0.21 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 2.38 | -0.13 | 2.76 | -4.40 | 3.21 | 2.06 |
| 2013 | -0.10 | 1.25 | -1.68 | 1.80 | -6.41 | 0.62 | -0.74 |
| 2014 | -0.07 | 1.60 | -0.82 | 0.52 | -5.66 | 1.17 | -0.23 |
| 2015 | -0.07 | 0.19 | -2.13 | 1.38 | -5.19 | -0.94 | -1.98 |
| 2016 | -0.57 | 1.99 | -0.29 | -0.73 | -6.98 | 2.86 | 1.76 |
| 2017 | 0.09 | 0.55 | -2.33 | 1.20 | -6.24 | 0.22 | -1.20 |
| 2018 | -0.12 | 0.12 | -2.20 | 1.06 | -4.85 | -0.87 | -1.95 |
| 2019 | -0.50 | 0.94 | -1.36 | -0.96 | -7.22 | 1.41 | 0.32 |
| 2020 | -0.03 | 1.74 | 1.07 | 1.62 | 0.01 | 1.21 | 0.81 |
| 2021 | -0.11 | 2.15 | 0.61 | 1.77 | -2.13 | 0.89 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.20

- Top 1% of name-days: 81% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 2.52% against 2.50%).
- Against the market: long side 1.35% a year (Sharpe 1.10), short side 1.15% (Sharpe 1.11; positive = its names lagged the market); long share 54%. Raw: long 9.23%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.34% | 0.37 | 0.33 |
| mid | 45% | 1.11% | 1.18 | 0.33 |
| high | 42% | 1.05% | 1.16 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCR@2004-01-02 | TPC | 0.036% | 1.4% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.032% | 1.3% | 1638 |
| UAUA@2006-02-02 | UAL | 0.031% | 1.2% | 2517 |
| BTE@2006-03-27 | BTE | -0.031% | -1.2% | 943 |
| NSI@2004-05-11 |  | -0.028% | -1.1% | 1822 |
| INSM@2004-01-02 | INSM | 0.026% | 1.1% | 1932 |
| SPLK@2012-04-19 | SPLK | 0.025% | 1.0% | 2079 |
| PODD@2007-05-15 | PODD | 0.024% | 0.9% | 2517 |
| NBL@2004-01-02 |  | 0.024% | 0.9% | 2224 |
| WLT@2004-01-02 | WLT | -0.023% | -0.9% | 627 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00175 | 112.4% | -0.1973% | -0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00139 | 124.5% | 0.1728% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00089 | 170.8% | 0.1525% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00145 | 95.1% | -0.1380% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00045 | 295.4% | -0.1340% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00119 | 112.2% | -0.1333% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 130.4% | 0.1304% | 0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00104 | 120.1% | -0.1250% | -0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00074 | 151.2% | -0.1123% | -0.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00133 | 83.0% | 0.1100% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.96

- Top 1% of name-days: 79% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.90% against 1.92%).
- Against the market: long side 1.04% a year (Sharpe 0.90), short side 0.88% (Sharpe 0.86; positive = its names lagged the market); long share 54%. Raw: long 8.92%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.40% | 0.46 | 0.33 |
| mid | 33% | 0.63% | 0.66 | 0.33 |
| high | 46% | 0.89% | 1.02 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.035% | 1.8% | 1339 |
| HOLI@2008-08-01 | HOLI | 0.031% | 1.6% | 2315 |
| CLF@2004-01-02 | CLF | -0.030% | -1.5% | 1972 |
| CWEI@2004-01-02 |  | -0.028% | -1.4% | 1293 |
| CD@2004-01-02 | CAR | -0.027% | -1.4% | 2402 |
| NBL@2004-01-02 |  | 0.027% | 1.4% | 2186 |
| BZH@2004-01-02 | BZH | 0.027% | 1.4% | 2129 |
| KPTI@2013-11-06 | KPTI | 0.026% | 1.4% | 1413 |
| INSM@2004-01-02 | INSM | 0.026% | 1.4% | 1884 |
| GCA@2005-09-23 | EVRI | 0.026% | 1.4% | 792 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00119 | 168.1% | 0.2008% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00105 | 170.8% | 0.1801% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 230.9% | 0.1779% | 0.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00137 | 95.1% | -0.1304% | -0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00098 | 112.2% | -0.1094% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00090 | 119.6% | 0.1079% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00049 | 193.5% | 0.0955% | 0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00078 | 120.1% | -0.0932% | -0.5% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00118 | 78.7% | -0.0932% | -0.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00085 | 108.3% | -0.0919% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.12 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **5,966**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
