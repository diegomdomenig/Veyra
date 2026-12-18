# r2_in5_buy_breadth__seas_w60

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; NB minus SEAS(NB), the mean NB of the windows ending 252, 504 and 756 sessions before; W = 60 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.06 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.89 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 14% / -8% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 2.19 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 62% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.45% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.76 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.65 | 0.62 |
| residual Sharpe after momentum and reversal | 1.06 | 0.98 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.85 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 2.19 | 2.68 |
| P&L t-stat, gross, unsmoothed | 1.97 | 1.97 |
| Sharpe, gross, best-net half-life | 0.76 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.76 | **1.06** | -0.14 | 0.00 | 0.21 |
| unsmoothed (h0) | 0.65 | 0.73 | -0.10 | 0.05 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.16 | -0.02 | 0.02 | -0.01 | -0.10 | -0.40 | -0.01 | -0.05 | -0.15 | 0.16 | 0.11 | 0.10 | 0.01 | -0.15 | 0.24 | 0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.65 | -0.21% | 0.76% | 6.1% |
| 2 | -0.10 | 0.57 | -0.12% | 0.59% | 4.7% |
| 5 | 0.02 | 0.62 | 0.02% | 0.52% | 4.1% |
| 10 | 0.10 | 0.66 | 0.13% | 0.47% | 3.7% |
| 20 | 0.17 | 0.68 | 0.22% | 0.42% | 3.3% |
| 40 | 0.27 | 0.73 | 0.36% | 0.37% | 2.9% |
| 60 | 0.32 | 0.76 | 0.44% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.12 | 0.12 | 0.10 | 0.11 | 0.13 | 0.14 | 0.14 | 0.14 | 0.13 | 0.14 | 0.14 | 0.16 | 0.15 | 0.15 | 0.14 | 0.13 | 0.13 | 0.14 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | -0.94 | -1.48 | -0.73 | -1.79 | -0.94 | -1.48 |
| 2013 | 0.48 | 0.11 | -0.45 | 1.00 | -0.08 | 0.11 | -0.45 |
| 2014 | 0.21 | 0.81 | 0.22 | 0.54 | -0.46 | 0.81 | 0.22 |
| 2015 | -0.08 | 0.20 | -0.25 | 0.37 | -0.49 | 0.20 | -0.25 |
| 2016 | 0.04 | 2.61 | 2.17 | 2.55 | 1.68 | 2.61 | 2.17 |
| 2017 | 0.04 | 0.81 | 0.31 | 0.56 | -0.39 | 0.81 | 0.31 |
| 2018 | -0.03 | 1.86 | 1.33 | 1.61 | 0.71 | 1.86 | 1.33 |
| 2019 | 0.57 | 2.72 | 2.28 | 1.88 | 1.11 | 2.72 | 2.28 |
| 2020 | -0.12 | 0.51 | 0.20 | -0.33 | -0.91 | 0.51 | 0.20 |
| 2021 | 0.18 | -0.85 | -1.25 | -0.30 | -1.05 | -0.85 | -1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.76

- Top 1% of name-days: 29% of the gross P&L (14% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.15% against 1.03%).
- Against the market: long side 0.54% a year (Sharpe 0.51), short side 0.45% (Sharpe 0.46; positive = its names lagged the market); long share 54%. Raw: long 8.42%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.51% | 0.63 | 0.35 |
| mid | 66% | 0.68% | 0.81 | 0.33 |
| high | -15% | -0.16% | -0.26 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.054% | -5.3% | 2285 |
| ESPR@2013-06-26 | ESPR | 0.053% | 5.2% | 1762 |
| FLGT@2016-09-29 | FLGT | -0.053% | -5.1% | 442 |
| AXSM@2015-11-19 | AXSM | 0.045% | 4.4% | 695 |
| BLNK@2018-02-14 | BLNK | 0.044% | 4.3% | 336 |
| EQT@2004-01-02 | EQT | -0.038% | -3.7% | 2517 |
| ERI@2014-09-22 | CZR | -0.038% | -3.7% | 1177 |
| TTD@2016-09-21 | TTD | -0.036% | -3.5% | 1070 |
| TDW@2004-01-02 | TDW | -0.035% | -3.4% | 1465 |
| OMI@2004-01-02 | OMI | 0.035% | 3.4% | 2367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00134 | 168.1% | -0.2252% | -2.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00132 | 140.1% | -0.1852% | -1.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00217 | -81.2% | 0.1764% | 1.7% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00136 | 119.6% | 0.1627% | 1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00057 | 281.1% | 0.1607% | 1.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00204 | 76.3% | 0.1558% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00079 | 193.5% | 0.1536% | 1.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00160 | 95.9% | -0.1534% | -1.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00147 | 103.9% | -0.1530% | -1.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00138 | 108.0% | -0.1492% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: 17% of the gross P&L (14% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 0.99% against 0.80%).
- Against the market: long side 0.34% a year (Sharpe 0.26), short side 0.45% (Sharpe 0.41; positive = its names lagged the market); long share 44%. Raw: long 8.22%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.57% | 0.74 | 0.35 |
| mid | 15% | 0.12% | 0.14 | 0.33 |
| high | 14% | 0.11% | 0.18 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.077% | -9.6% | 985 |
| VRX@2004-01-02 | BHC | 0.057% | 7.0% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.042% | -5.2% | 2517 |
| CWEI@2004-01-02 |  | 0.038% | 4.7% | 1340 |
| MTSC@2004-01-02 |  | -0.037% | -4.6% | 2348 |
| BZH@2004-01-02 | BZH | 0.036% | 4.5% | 2307 |
| CRC@2014-12-01 | CRC | 0.036% | 4.5% | 943 |
| OSTK@2004-01-02 | OSTK | 0.036% | 4.4% | 2181 |
| INSY@2013-05-02 | INSY | -0.035% | -4.4% | 1176 |
| CRR@2004-01-02 | CRR | 0.034% | 4.2% | 1721 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00150 | 168.1% | -0.2515% | -3.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00119 | 145.0% | -0.1723% | -2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00089 | 193.5% | -0.1722% | -2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00100 | 171.6% | -0.1712% | -2.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00154 | -81.2% | 0.1254% | 1.6% | yes |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00140 | 86.9% | -0.1219% | -1.5% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00159 | 76.6% | -0.1216% | -1.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00127 | 95.1% | -0.1208% | -1.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00097 | 121.7% | -0.1178% | -1.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00102 | 114.4% | -0.1171% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.10 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **32,300**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
