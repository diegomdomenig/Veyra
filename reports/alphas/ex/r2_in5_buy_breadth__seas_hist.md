# r2_in5_buy_breadth__seas_hist

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; -SEAS(NB) where NB = 0, else 0: the habitual buyers who are silent now (windows ending 252, 504, 756 sessions before); W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.84 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.96 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -53% / 14% / -34% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.46 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.66 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.83 | 0.66 |
| residual Sharpe after momentum and reversal | 0.84 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.66 |
| rank IC x 100 | -0.05 | 0.07 |
| IC t-stat | -0.46 | 0.70 |
| P&L t-stat, gross, unsmoothed | 2.59 | 2.06 |
| Sharpe, gross, best-net half-life | 0.83 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.83 | **0.84** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.83 | 0.72 | 0.03 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.00 | 0.13 | 0.14 | -0.07 | -0.06 | 0.02 | 0.04 | 0.23 | -0.06 | -0.15 | -0.20 | -0.15 | -0.30 | 0.09 | 0.20 | 0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.83 | -0.50% | 1.30% | 10.3% |
| 2 | -0.17 | 0.79 | -0.21% | 0.95% | 7.5% |
| 5 | -0.10 | 0.74 | -0.12% | 0.77% | 6.1% |
| 10 | 0.00 | 0.74 | 0.00% | 0.63% | 5.0% |
| 20 | 0.12 | 0.76 | 0.15% | 0.50% | 4.0% |
| 40 | 0.28 | 0.81 | 0.35% | 0.40% | 3.2% |
| 60 | 0.35 | 0.83 | 0.45% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.05 | -0.04 | -0.06 | -0.06 | -0.08 | -0.07 | -0.07 | -0.05 | -0.07 | -0.07 | -0.11 | -0.07 | -0.07 | -0.07 | -0.06 | -0.04 | -0.09 | -0.07 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | -0.95 | -1.52 | -0.61 | -2.12 | -0.95 | -1.52 |
| 2013 | 0.60 | -1.11 | -1.76 | 0.70 | -0.64 | -1.11 | -1.76 |
| 2014 | 0.38 | 1.31 | 0.74 | 0.86 | -0.72 | 1.31 | 0.74 |
| 2015 | -0.29 | 1.00 | 0.46 | 0.10 | -1.18 | 1.00 | 0.46 |
| 2016 | -0.13 | 1.27 | 0.75 | 2.41 | 1.18 | 1.27 | 0.75 |
| 2017 | -0.36 | 0.52 | -0.06 | -0.11 | -1.47 | 0.52 | -0.06 |
| 2018 | -0.19 | 2.42 | 1.90 | 1.69 | 0.51 | 2.42 | 1.90 |
| 2019 | -0.41 | 1.12 | 0.64 | 1.01 | -0.31 | 1.12 | 0.64 |
| 2020 | -0.44 | 1.77 | 1.41 | 1.81 | 0.85 | 1.77 | 1.41 |
| 2021 | 0.09 | 0.13 | -0.25 | -0.09 | -1.10 | 0.13 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.83

- Top 1% of name-days: -53% of the gross P&L (14% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.17% against 1.06%).
- Against the market: long side 0.60% a year (Sharpe 0.97), short side 0.44% (Sharpe 0.42; positive = its names lagged the market); long share 58%. Raw: long 8.47%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.41% | 0.51 | 0.35 |
| mid | 57% | 0.60% | 0.71 | 0.33 |
| high | 4% | 0.04% | 0.06 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.062% | -5.9% | 985 |
| FLGT@2016-09-29 | FLGT | -0.052% | -4.9% | 442 |
| TSLA@2010-06-29 | TSLA | -0.043% | -4.0% | 2517 |
| X@2004-01-02 | X | -0.041% | -3.9% | 2517 |
| ARQL@2004-01-02 |  | -0.040% | -3.8% | 169 |
| ERI@2014-09-22 | CZR | -0.040% | -3.8% | 1177 |
| EXAS@2004-01-02 | EXAS | -0.040% | -3.7% | 2517 |
| PAYC@2014-04-15 | PAYC | -0.038% | -3.6% | 1701 |
| SGMS@2004-01-02 | SGMS | -0.036% | -3.4% | 2517 |
| BAS@2005-12-09 | BAS | 0.035% | 3.3% | 1383 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00222 | 140.1% | -0.3110% | -2.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00086 | 281.1% | 0.2421% | 2.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00080 | 295.4% | 0.2357% | 2.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00205 | 103.9% | -0.2127% | -2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00117 | 168.1% | -0.1958% | -1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00109 | 171.6% | -0.1866% | -1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1771% | -1.7% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00288 | 61.5% | -0.1770% | -1.7% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.00268 | 60.2% | -0.1613% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00111 | 145.0% | -0.1604% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: -106% of the gross P&L (16% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 0.98% against 1.05%).
- Against the market: long side 0.36% a year (Sharpe 0.41), short side 0.70% (Sharpe 0.48; positive = its names lagged the market); long share 34%. Raw: long 8.22%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.54% | 0.64 | 0.35 |
| mid | 31% | 0.32% | 0.36 | 0.33 |
| high | 18% | 0.19% | 0.28 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.068% | 6.4% | 1302 |
| ASPS@2009-08-10 | ASPS | 0.053% | 5.0% | 2223 |
| EPZM@2013-05-31 | EPZM | -0.051% | -4.9% | 1784 |
| ITCI@2014-01-31 | ITCI | -0.048% | -4.6% | 1595 |
| CREE@2004-01-02 | WOLF | -0.047% | -4.5% | 2517 |
| INSM@2004-01-02 | INSM | -0.047% | -4.5% | 2055 |
| EXAS@2004-01-02 | EXAS | -0.047% | -4.4% | 2517 |
| WATT@2014-03-28 | WATT | -0.042% | -4.0% | 669 |
| CWEI@2004-01-02 |  | 0.041% | 3.9% | 1340 |
| VRTV@2014-07-02 | VRTV | 0.040% | 3.9% | 942 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00188 | 168.1% | -0.3163% | -3.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00265 | -87.3% | 0.2317% | 2.2% | yes |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00355 | 61.5% | -0.2179% | -2.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00264 | -81.2% | 0.2144% | 2.0% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2077% | -2.0% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00355 | -55.6% | 0.1972% | 1.9% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.00307 | -60.9% | 0.1871% | 1.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00151 | 121.7% | -0.1841% | -1.8% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.00368 | -48.9% | 0.1800% | 1.7% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00245 | 72.5% | -0.1779% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.06 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **32,426**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
