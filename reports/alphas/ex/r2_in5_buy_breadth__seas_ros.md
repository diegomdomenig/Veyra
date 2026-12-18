# r2_in5_buy_breadth__seas_ros

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; NB minus SEAS(NB), the mean NB of the windows ending 252, 504 and 756 sessions before, divided by sqrt(ROSTER + 1); W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.09 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.01 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 15% / -18% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 77% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.53% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.84 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.68 | 0.60 |
| residual Sharpe after momentum and reversal | 1.09 | 1.03 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.97 |
| rank IC x 100 | 0.05 | 0.10 |
| IC t-stat | 0.54 | 1.22 |
| P&L t-stat, gross, unsmoothed | 2.02 | 1.92 |
| Sharpe, gross, best-net half-life | 0.85 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.85 | **1.09** | -0.13 | 0.01 | 0.18 |
| unsmoothed (h0) | 0.68 | 0.67 | -0.05 | 0.05 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.14 | -0.04 | 0.03 | -0.02 | -0.09 | -0.37 | -0.03 | -0.04 | -0.13 | 0.14 | 0.10 | 0.11 | 0.01 | -0.13 | 0.20 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | 0.68 | -0.82% | 1.51% | 12.0% |
| 2 | -0.37 | 0.59 | -0.52% | 1.09% | 8.6% |
| 5 | -0.23 | 0.59 | -0.31% | 0.88% | 7.0% |
| 10 | -0.07 | 0.64 | -0.09% | 0.70% | 5.6% |
| 20 | 0.10 | 0.70 | 0.13% | 0.55% | 4.4% |
| 40 | 0.29 | 0.80 | 0.40% | 0.44% | 3.5% |
| 60 | 0.38 | 0.85 | 0.52% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.02 | 0.02 | 0.01 | 0.04 | 0.04 | 0.03 | 0.03 | 0.01 | 0.00 | 0.04 | -0.01 | 0.02 | -0.01 | 0.00 | -0.01 | -0.02 | -0.05 | -0.04 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | -1.14 | -1.68 | -0.65 | -2.18 | -1.14 | -1.68 |
| 2013 | 0.48 | 0.19 | -0.38 | 1.19 | -0.30 | 0.19 | -0.38 |
| 2014 | 0.33 | 0.99 | 0.39 | 0.00 | -1.62 | 0.99 | 0.39 |
| 2015 | -0.32 | -0.02 | -0.51 | -0.42 | -1.67 | -0.02 | -0.51 |
| 2016 | -0.11 | 2.58 | 2.10 | 2.95 | 1.70 | 2.58 | 2.10 |
| 2017 | -0.17 | 0.94 | 0.38 | 0.11 | -1.36 | 0.94 | 0.38 |
| 2018 | -0.01 | 1.80 | 1.25 | 1.58 | 0.22 | 1.80 | 1.25 |
| 2019 | 0.25 | 2.45 | 1.99 | 1.84 | 0.56 | 2.45 | 1.99 |
| 2020 | -0.29 | 0.76 | 0.42 | -0.08 | -1.02 | 0.76 | 0.42 |
| 2021 | 0.21 | -0.06 | -0.49 | 0.40 | -0.75 | -0.06 | -0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.85

- Top 1% of name-days: 21% of the gross P&L (15% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 1.32% against 1.16%).
- Against the market: long side 0.60% a year (Sharpe 0.54), short side 0.53% (Sharpe 0.48; positive = its names lagged the market); long share 53%. Raw: long 8.48%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.52% | 0.61 | 0.36 |
| mid | 57% | 0.67% | 0.73 | 0.33 |
| high | -2% | -0.02% | -0.03 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.070% | -6.0% | 985 |
| AXSM@2015-11-19 | AXSM | 0.058% | 5.0% | 695 |
| FLGT@2016-09-29 | FLGT | -0.057% | -4.9% | 442 |
| EQT@2004-01-02 | EQT | -0.050% | -4.3% | 2517 |
| ARQL@2004-01-02 |  | -0.044% | -3.8% | 169 |
| ERI@2014-09-22 | CZR | -0.042% | -3.6% | 1177 |
| X@2004-01-02 | X | -0.042% | -3.6% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.041% | 3.6% | 1762 |
| BLNK@2018-02-14 | BLNK | 0.039% | 3.3% | 336 |
| TEX@2004-01-02 | TEX | -0.038% | -3.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00256 | 140.1% | -0.3588% | -3.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00318 | -81.2% | 0.2583% | 2.2% | yes |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00138 | 168.1% | -0.2325% | -2.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00200 | 103.9% | -0.2079% | -1.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00070 | 281.1% | 0.1979% | 1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00132 | 145.0% | -0.1909% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00058 | 295.4% | 0.1709% | 1.5% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00275 | 61.5% | -0.1691% | -1.5% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.00267 | 60.2% | -0.1606% | -1.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00176 | -87.3% | 0.1540% | 1.3% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 12% of the gross P&L (18% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 0.95% against 0.94%).
- Against the market: long side 0.28% a year (Sharpe 0.19), short side 0.66% (Sharpe 0.44; positive = its names lagged the market); long share 30%. Raw: long 8.16%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 0.77% | 0.86 | 0.36 |
| mid | -1% | -0.01% | -0.01 | 0.33 |
| high | 19% | 0.18% | 0.25 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.095% | 10.1% | 1302 |
| ASPS@2009-08-10 | ASPS | 0.073% | 7.7% | 2223 |
| EPZM@2013-05-31 | EPZM | -0.061% | -6.5% | 1784 |
| VRX@2004-01-02 | BHC | 0.060% | 6.4% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.058% | -6.1% | 1595 |
| LE@2014-04-07 | LE | 0.056% | 5.9% | 1701 |
| TEX@2004-01-02 | TEX | -0.053% | -5.6% | 2517 |
| CWEI@2004-01-02 |  | 0.049% | 5.2% | 1340 |
| INSM@2004-01-02 | INSM | -0.048% | -5.1% | 2055 |
| FCBP@2004-01-02 | PACW | -0.048% | -5.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00189 | 168.1% | -0.3180% | -3.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00267 | -81.2% | 0.2164% | 2.3% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00111 | 193.5% | -0.2150% | -2.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00232 | -87.3% | 0.2022% | 2.2% | yes |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00138 | 140.1% | -0.1934% | -2.1% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00314 | 61.5% | -0.1930% | -2.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00152 | 121.7% | -0.1854% | -2.0% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00331 | -55.6% | 0.1838% | 2.0% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00247 | 72.5% | -0.1790% | -1.9% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.00364 | -48.9% | 0.1781% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.08 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **32,482**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
