# r2_in5_buy_breadth__seas1

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; NB minus NB of the window ending 252 sessions before (one year only); W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.73 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 18% / -25% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / 0.47% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.50 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.21 | 0.23 |
| residual Sharpe after momentum and reversal | 0.73 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.55 |
| rank IC x 100 | 0.10 | 0.11 |
| IC t-stat | 0.79 | 0.99 |
| P&L t-stat, gross, unsmoothed | 0.62 | 0.72 |
| Sharpe, gross, best-net half-life | 0.45 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.45 | **0.73** | -0.21 | 0.03 | 0.30 |
| unsmoothed (h0) | 0.21 | 0.21 | -0.10 | 0.07 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.18 | -0.10 | 0.00 | 0.00 | -0.05 | -0.47 | -0.06 | -0.06 | -0.15 | 0.22 | 0.21 | 0.21 | 0.15 | -0.18 | 0.30 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | 0.21 | -1.60% | 1.75% | 13.9% |
| 2 | -0.58 | 0.22 | -1.07% | 1.23% | 9.7% |
| 5 | -0.41 | 0.26 | -0.74% | 0.97% | 7.7% |
| 10 | -0.25 | 0.32 | -0.45% | 0.76% | 6.0% |
| 20 | -0.11 | 0.39 | -0.18% | 0.59% | 4.7% |
| 40 | 0.01 | 0.44 | 0.02% | 0.47% | 3.7% |
| 60 | 0.06 | 0.45 | 0.10% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.08 | 0.02 | 0.04 | 0.10 | 0.10 | 0.09 | 0.12 | 0.06 | 0.05 | 0.11 | 0.12 | 0.12 | 0.09 | 0.09 | 0.06 | 0.05 | 0.02 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | -0.09 | -0.58 | 0.34 | -0.94 | -0.09 | -0.58 |
| 2013 | 0.37 | 0.75 | 0.25 | 2.19 | 0.98 | 0.75 | 0.25 |
| 2014 | 0.61 | -0.17 | -0.68 | -0.54 | -1.78 | -0.17 | -0.68 |
| 2015 | -0.28 | -0.68 | -1.02 | -0.55 | -1.59 | -0.68 | -1.02 |
| 2016 | -0.10 | 2.52 | 2.05 | 1.90 | 0.81 | 2.52 | 2.05 |
| 2017 | -0.00 | 0.25 | -0.25 | -0.74 | -1.92 | 0.25 | -0.25 |
| 2018 | 0.08 | 0.47 | 0.05 | 0.17 | -1.01 | 0.47 | 0.05 |
| 2019 | 0.20 | 1.86 | 1.50 | 1.16 | 0.01 | 1.86 | 1.50 |
| 2020 | -0.62 | 0.43 | 0.15 | -0.45 | -1.27 | 0.43 | 0.15 |
| 2021 | 0.46 | -0.49 | -0.89 | -0.75 | -1.65 | -0.49 | -0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.45

- Top 1% of name-days: 59% of the gross P&L (18% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.86% against 0.78%).
- Against the market: long side 0.28% a year (Sharpe 0.16), short side 0.47% (Sharpe 0.36; positive = its names lagged the market); long share 37%. Raw: long 8.16%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.42% | 0.42 | 0.36 |
| mid | 78% | 0.61% | 0.56 | 0.33 |
| high | -32% | -0.25% | -0.31 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.071% | 9.1% | 695 |
| GME@2004-01-02 | GME | -0.068% | -8.7% | 2285 |
| BLNK@2018-02-14 | BLNK | 0.060% | 7.7% | 336 |
| CADE@2017-04-13 | CADE | -0.054% | -6.9% | 775 |
| EXXI@2007-08-01 | EXXI | 0.054% | 6.9% | 733 |
| REXX@2007-07-25 | REXX | -0.052% | -6.7% | 839 |
| TROX@2012-06-18 | TROX | -0.052% | -6.6% | 1658 |
| ARQL@2004-01-02 |  | -0.051% | -6.6% | 169 |
| MARA@2014-07-28 | MARA | -0.050% | -6.5% | 251 |
| EQT@2004-01-02 | EQT | -0.049% | -6.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00471 | -81.2% | 0.3826% | 4.9% | yes |
| 2012-05-04 | BODY@2010-10-15 | BODY | -0.00572 | -48.6% | 0.2777% | 3.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00120 | 193.5% | 0.2330% | 3.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00248 | 87.7% | 0.2178% | 2.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00195 | 103.9% | -0.2027% | -2.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00207 | 97.6% | -0.2020% | -2.6% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00238 | 82.2% | -0.1958% | -2.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00127 | 146.0% | 0.1854% | 2.4% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.00337 | -54.2% | 0.1826% | 2.3% |  |
| 2019-06-14 | ARQL@2004-01-02 | ARQL | -0.00598 | 30.4% | -0.1816% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: 76% of the gross P&L (24% of the absolute contributions); top 10 names: 81%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.47% against 0.40%).
- Against the market: long side -0.35% a year (Sharpe -0.17), short side 0.75% (Sharpe 0.40; positive = its names lagged the market); long share -90%. Raw: long 7.52%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 117% | 0.46% | 0.40 | 0.35 |
| mid | -12% | -0.05% | -0.04 | 0.32 |
| high | -5% | -0.02% | -0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.098% | 24.7% | 2223 |
| AXK@2004-01-02 | AXDX | 0.097% | 24.5% | 1302 |
| AXSM@2015-11-19 | AXSM | 0.084% | 21.2% | 695 |
| ZONA@2004-01-02 | RPRX | -0.081% | -20.3% | 674 |
| CADE@2017-04-13 | CADE | -0.077% | -19.5% | 775 |
| ANGI@2011-11-17 | ANGI | -0.074% | -18.7% | 2034 |
| LE@2014-04-07 | LE | 0.072% | 18.3% | 1701 |
| CWEI@2004-01-02 |  | 0.070% | 17.7% | 1340 |
| DBD@2004-01-02 | DBD | 0.067% | 16.9% | 1932 |
| CEMP@2012-02-03 | CEMP | 0.066% | 16.6% | 484 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00719 | 72.5% | -0.5213% | -13.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00428 | 97.6% | -0.4177% | -10.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00483 | -81.2% | 0.3923% | 9.9% | yes |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.00558 | -60.9% | 0.3395% | 8.6% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00524 | 61.5% | -0.3222% | -8.1% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00431 | -73.9% | 0.3181% | 8.0% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | -0.00658 | 48.2% | -0.3171% | -8.0% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.00549 | 56.9% | -0.3124% | -7.9% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | -0.00638 | 49.0% | -0.3123% | -7.9% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00402 | -68.8% | 0.2762% | 7.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.18 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **32,342**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
