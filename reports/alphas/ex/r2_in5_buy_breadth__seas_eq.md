# r2_in5_buy_breadth__seas_eq

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; NB minus SEAS(NB), the mean NB of the windows ending 252, 504 and 756 sessions before; every buyer counted once; W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.08 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.00 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 15% / -11% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.91 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 77% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / 0.54% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.85 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.69 | 0.60 |
| residual Sharpe after momentum and reversal | 1.08 | 1.03 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.95 |
| rank IC x 100 | 0.09 | 0.11 |
| IC t-stat | 0.91 | 1.35 |
| P&L t-stat, gross, unsmoothed | 2.06 | 1.91 |
| Sharpe, gross, best-net half-life | 0.86 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.86 | **1.08** | -0.12 | 0.01 | 0.16 |
| unsmoothed (h0) | 0.69 | 0.67 | -0.05 | 0.05 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.14 | -0.03 | 0.04 | -0.02 | -0.08 | -0.35 | -0.03 | -0.02 | -0.13 | 0.14 | 0.09 | 0.10 | 0.00 | -0.12 | 0.18 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | 0.69 | -0.81% | 1.51% | 12.0% |
| 2 | -0.37 | 0.61 | -0.50% | 1.08% | 8.6% |
| 5 | -0.22 | 0.60 | -0.30% | 0.88% | 6.9% |
| 10 | -0.06 | 0.65 | -0.08% | 0.70% | 5.6% |
| 20 | 0.12 | 0.73 | 0.16% | 0.55% | 4.4% |
| 40 | 0.32 | 0.83 | 0.42% | 0.44% | 3.5% |
| 60 | 0.39 | 0.86 | 0.53% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.06 | 0.05 | 0.04 | 0.07 | 0.08 | 0.06 | 0.05 | 0.05 | 0.04 | 0.07 | 0.02 | 0.04 | 0.01 | 0.02 | 0.02 | 0.01 | -0.01 | -0.00 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | -0.76 | -1.27 | -0.40 | -1.94 | -0.76 | -1.27 |
| 2013 | 0.51 | 0.01 | -0.57 | 1.26 | -0.24 | 0.01 | -0.57 |
| 2014 | 0.41 | 0.94 | 0.33 | 0.13 | -1.51 | 0.94 | 0.33 |
| 2015 | -0.28 | 0.19 | -0.29 | -0.37 | -1.65 | 0.19 | -0.29 |
| 2016 | -0.13 | 2.31 | 1.83 | 2.81 | 1.56 | 2.31 | 1.83 |
| 2017 | -0.13 | 0.99 | 0.42 | 0.17 | -1.32 | 0.99 | 0.42 |
| 2018 | 0.01 | 1.82 | 1.27 | 1.42 | 0.05 | 1.82 | 1.27 |
| 2019 | 0.29 | 2.42 | 1.97 | 1.97 | 0.67 | 2.42 | 1.97 |
| 2020 | -0.23 | 0.86 | 0.50 | -0.24 | -1.19 | 0.86 | 0.50 |
| 2021 | 0.24 | -0.11 | -0.55 | 0.42 | -0.74 | -0.11 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.86

- Top 1% of name-days: 24% of the gross P&L (15% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 1.29% against 1.18%).
- Against the market: long side 0.61% a year (Sharpe 0.55), short side 0.54% (Sharpe 0.49; positive = its names lagged the market); long share 53%. Raw: long 8.49%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.47% | 0.57 | 0.35 |
| mid | 62% | 0.73% | 0.79 | 0.33 |
| high | -2% | -0.02% | -0.04 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.066% | -5.6% | 985 |
| AXSM@2015-11-19 | AXSM | 0.056% | 4.8% | 695 |
| FLGT@2016-09-29 | FLGT | -0.051% | -4.3% | 442 |
| EQT@2004-01-02 | EQT | -0.050% | -4.3% | 2517 |
| ERI@2014-09-22 | CZR | -0.049% | -4.1% | 1177 |
| ARQL@2004-01-02 |  | -0.042% | -3.6% | 169 |
| ESPR@2013-06-26 | ESPR | 0.039% | 3.3% | 1762 |
| BAS@2005-12-09 | BAS | 0.039% | 3.3% | 1383 |
| BLNK@2018-02-14 | BLNK | 0.038% | 3.2% | 336 |
| X@2004-01-02 | X | -0.038% | -3.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00233 | 199.7% | 0.4653% | 4.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00237 | 140.1% | -0.3316% | -2.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00321 | -81.2% | 0.2602% | 2.2% | yes |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00121 | 168.1% | -0.2041% | -1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00070 | 281.1% | 0.1959% | 1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00134 | 145.0% | -0.1942% | -1.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00186 | 103.9% | -0.1937% | -1.6% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00288 | 61.5% | -0.1770% | -1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00054 | 295.4% | 0.1597% | 1.4% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.00264 | 60.2% | -0.1592% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 15% of the gross P&L (18% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 0.94% against 0.94%).
- Against the market: long side 0.28% a year (Sharpe 0.18), short side 0.67% (Sharpe 0.44; positive = its names lagged the market); long share 29%. Raw: long 8.15%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 0.72% | 0.81 | 0.35 |
| mid | 4% | 0.04% | 0.04 | 0.32 |
| high | 20% | 0.19% | 0.26 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.094% | 10.0% | 1302 |
| ASPS@2009-08-10 | ASPS | 0.070% | 7.4% | 2223 |
| EPZM@2013-05-31 | EPZM | -0.061% | -6.5% | 1784 |
| VRX@2004-01-02 | BHC | 0.058% | 6.2% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.057% | -6.0% | 1595 |
| LE@2014-04-07 | LE | 0.049% | 5.2% | 1701 |
| INSM@2004-01-02 | INSM | -0.048% | -5.0% | 2055 |
| FCBP@2004-01-02 | PACW | -0.047% | -4.9% | 2517 |
| ANGI@2011-11-17 | ANGI | -0.045% | -4.8% | 2034 |
| BKD@2005-11-22 | BKD | 0.044% | 4.7% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00188 | 168.1% | -0.3155% | -3.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00127 | 199.7% | 0.2528% | 2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00115 | 193.5% | -0.2222% | -2.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00270 | -81.2% | 0.2191% | 2.3% | yes |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00327 | 61.5% | -0.2010% | -2.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00227 | -87.3% | 0.1985% | 2.1% | yes |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.00297 | -60.9% | 0.1805% | 1.9% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00325 | -55.6% | 0.1804% | 1.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00128 | 140.1% | -0.1798% | -1.9% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.00342 | -48.9% | 0.1671% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.12 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **32,454**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
