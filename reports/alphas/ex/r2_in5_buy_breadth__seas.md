# r2_in5_buy_breadth__seas

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; NB minus SEAS(NB), the mean NB of the windows ending 252, 504 and 756 sessions before (variant e); W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.09 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.02 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 15% / -18% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.71 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 77% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.53% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.84 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.68 | 0.60 |
| residual Sharpe after momentum and reversal | 1.09 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.96 |
| rank IC x 100 | 0.07 | 0.10 |
| IC t-stat | 0.71 | 1.17 |
| P&L t-stat, gross, unsmoothed | 2.02 | 1.91 |
| Sharpe, gross, best-net half-life | 0.86 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.86 | **1.09** | -0.12 | 0.01 | 0.17 |
| unsmoothed (h0) | 0.68 | 0.66 | -0.05 | 0.05 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.14 | -0.03 | 0.04 | -0.02 | -0.08 | -0.36 | -0.03 | -0.02 | -0.13 | 0.13 | 0.09 | 0.11 | -0.00 | -0.12 | 0.19 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 0.68 | -0.82% | 1.51% | 12.0% |
| 2 | -0.38 | 0.59 | -0.52% | 1.08% | 8.6% |
| 5 | -0.23 | 0.59 | -0.32% | 0.88% | 6.9% |
| 10 | -0.07 | 0.64 | -0.10% | 0.70% | 5.6% |
| 20 | 0.10 | 0.71 | 0.13% | 0.55% | 4.4% |
| 40 | 0.30 | 0.81 | 0.40% | 0.44% | 3.5% |
| 60 | 0.38 | 0.86 | 0.52% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.04 | 0.04 | 0.03 | 0.06 | 0.06 | 0.05 | 0.05 | 0.03 | 0.03 | 0.06 | 0.01 | 0.04 | 0.01 | 0.02 | 0.01 | -0.00 | -0.03 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | -1.18 | -1.73 | -0.67 | -2.21 | -1.18 | -1.73 |
| 2013 | 0.50 | 0.18 | -0.40 | 1.19 | -0.31 | 0.18 | -0.40 |
| 2014 | 0.36 | 0.95 | 0.34 | -0.01 | -1.65 | 0.95 | 0.34 |
| 2015 | -0.28 | -0.01 | -0.50 | -0.37 | -1.64 | -0.01 | -0.50 |
| 2016 | -0.12 | 2.56 | 2.08 | 2.91 | 1.65 | 2.56 | 2.08 |
| 2017 | -0.15 | 1.02 | 0.46 | 0.15 | -1.34 | 1.02 | 0.46 |
| 2018 | -0.01 | 1.81 | 1.26 | 1.53 | 0.16 | 1.81 | 1.26 |
| 2019 | 0.28 | 2.43 | 1.97 | 1.85 | 0.56 | 2.43 | 1.97 |
| 2020 | -0.29 | 0.82 | 0.47 | -0.08 | -1.03 | 0.82 | 0.47 |
| 2021 | 0.24 | -0.07 | -0.50 | 0.44 | -0.72 | -0.07 | -0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.86

- Top 1% of name-days: 21% of the gross P&L (15% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 1.32% against 1.16%).
- Against the market: long side 0.60% a year (Sharpe 0.55), short side 0.53% (Sharpe 0.49; positive = its names lagged the market); long share 53%. Raw: long 8.48%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.51% | 0.61 | 0.36 |
| mid | 57% | 0.66% | 0.73 | 0.33 |
| high | -1% | -0.01% | -0.02 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.067% | -5.8% | 985 |
| AXSM@2015-11-19 | AXSM | 0.057% | 4.9% | 695 |
| FLGT@2016-09-29 | FLGT | -0.055% | -4.8% | 442 |
| EQT@2004-01-02 | EQT | -0.051% | -4.4% | 2517 |
| X@2004-01-02 | X | -0.043% | -3.7% | 2517 |
| ARQL@2004-01-02 |  | -0.043% | -3.7% | 169 |
| ERI@2014-09-22 | CZR | -0.042% | -3.6% | 1177 |
| ESPR@2013-06-26 | ESPR | 0.041% | 3.6% | 1762 |
| TEX@2004-01-02 | TEX | -0.039% | -3.3% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.038% | 3.3% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00232 | 140.1% | -0.3248% | -2.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00318 | -81.2% | 0.2584% | 2.2% | yes |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00134 | 168.1% | -0.2258% | -1.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00195 | 103.9% | -0.2021% | -1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00069 | 281.1% | 0.1932% | 1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00130 | 145.0% | -0.1883% | -1.6% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00278 | 61.5% | -0.1707% | -1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00056 | 295.4% | 0.1652% | 1.4% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.00263 | 60.2% | -0.1584% | -1.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00176 | -87.3% | 0.1536% | 1.3% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 18% of the gross P&L (18% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 0.94% against 0.93%).
- Against the market: long side 0.27% a year (Sharpe 0.18), short side 0.66% (Sharpe 0.44; positive = its names lagged the market); long share 29%. Raw: long 8.15%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 0.76% | 0.86 | 0.35 |
| mid | -1% | -0.01% | -0.01 | 0.32 |
| high | 20% | 0.19% | 0.26 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.091% | 9.8% | 1302 |
| ASPS@2009-08-10 | ASPS | 0.071% | 7.6% | 2223 |
| VRX@2004-01-02 | BHC | 0.061% | 6.5% | 2517 |
| EPZM@2013-05-31 | EPZM | -0.060% | -6.4% | 1784 |
| LE@2014-04-07 | LE | 0.055% | 5.9% | 1701 |
| ITCI@2014-01-31 | ITCI | -0.054% | -5.8% | 1595 |
| TEX@2004-01-02 | TEX | -0.053% | -5.6% | 2517 |
| FCBP@2004-01-02 | PACW | -0.049% | -5.3% | 2517 |
| INSM@2004-01-02 | INSM | -0.047% | -5.0% | 2055 |
| CWEI@2004-01-02 |  | 0.045% | 4.9% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00189 | 168.1% | -0.3173% | -3.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00261 | -81.2% | 0.2122% | 2.3% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2063% | -2.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00231 | -87.3% | 0.2017% | 2.2% | yes |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00316 | 61.5% | -0.1944% | -2.1% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00330 | -55.6% | 0.1831% | 2.0% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.00360 | -48.9% | 0.1762% | 1.9% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.00289 | -60.9% | 0.1760% | 1.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00144 | 121.7% | -0.1756% | -1.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00124 | 140.1% | -0.1743% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.09 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **31,656**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
