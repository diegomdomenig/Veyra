# r2_nw7_large_move_no_news_reversal__up_hold21

Up leg held flat for 21 sessions, against every other name at 0.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.18** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.02 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.28 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 15% / 5% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.36 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.06 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.83% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / 0.95% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.18 | 0.99 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.67 | 0.44 |
| residual Sharpe after momentum and reversal | 1.02 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 1.28 | 1.06 |
| rank IC x 100 | -0.05 | 0.15 |
| IC t-stat | -0.36 | 1.26 |
| P&L t-stat, gross, unsmoothed | 2.06 | 1.41 |
| Sharpe, gross, best-net half-life | 1.18 | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 | 0.57 |
| best-net half-life | 40 | 60 |
| style R² | 0.17 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.18 | **1.02** | 0.02 | 0.08 | 0.05 |
| unsmoothed (h0) | 0.67 | 0.31 | 0.05 | 0.25 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.00 | -0.02 | -0.05 | 0.04 | 0.24 | 0.06 | -0.16 | 0.17 | -0.17 | -0.03 | -0.06 | 0.08 | 0.00 | 0.12 | 0.17 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.67 | -0.46% | 1.57% | 12.5% |
| 2 | 0.01 | 0.74 | 0.01% | 1.13% | 9.0% |
| 5 | 0.14 | 0.85 | 0.23% | 0.96% | 7.6% |
| 10 | 0.33 | 1.03 | 0.50% | 0.80% | 6.3% |
| 20 | 0.54 | 1.18 | 0.75% | 0.64% | 5.1% |
| 40 | 0.62 | 1.18 | 0.83% | 0.51% | 4.1% |
| 60 | 0.61 | 1.12 | 0.84% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.07 | -0.03 | -0.09 | -0.09 | -0.10 | -0.10 | -0.05 | -0.08 | -0.05 | -0.06 | -0.09 | -0.12 | -0.05 | -0.03 | -0.05 | -0.10 | -0.16 | -0.14 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 2.50 | 1.62 | 2.66 | 1.19 | 1.99 | 1.27 |
| 2013 | 0.07 | 1.16 | 0.30 | -0.47 | -2.02 | 1.55 | 0.83 |
| 2014 | -0.52 | 1.83 | 0.93 | 1.78 | 0.52 | 1.96 | 1.17 |
| 2015 | 0.39 | 2.38 | 1.58 | 1.28 | 0.14 | 2.57 | 1.91 |
| 2016 | -0.26 | -1.25 | -1.82 | -2.14 | -3.22 | -0.79 | -1.27 |
| 2017 | -0.27 | 0.82 | 0.13 | -0.12 | -1.25 | 0.85 | 0.26 |
| 2018 | -0.25 | 0.79 | 0.02 | 0.56 | -0.63 | 0.97 | 0.29 |
| 2019 | -0.14 | 2.22 | 1.59 | 1.88 | 0.91 | 1.74 | 1.19 |
| 2020 | -0.18 | 1.50 | 1.04 | 0.64 | 0.12 | 1.63 | 1.18 |
| 2021 | 0.47 | 1.16 | 0.64 | 1.52 | 0.69 | 0.62 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.18

- Top 1% of name-days: 16% of the gross P&L (15% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 1.70% against 1.63%).
- Against the market: long side 0.67% a year (Sharpe 0.96), short side 0.97% (Sharpe 0.83; positive = its names lagged the market); long share 41%. Raw: long 8.53%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.68% | 0.75 | 0.38 |
| mid | 35% | 0.57% | 0.67 | 0.34 |
| high | 24% | 0.38% | 0.48 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.051% | -3.1% | 2285 |
| GERN@2004-01-02 | GERN | 0.046% | 2.8% | 81 |
| NVAX@2004-01-02 | NVAX | 0.041% | 2.5% | 985 |
| AVII@2004-01-02 | SRPT | 0.039% | 2.4% | 2328 |
| PBF@2012-12-13 | PBF | -0.039% | -2.4% | 1974 |
| ICPT@2012-10-11 | ICPT | 0.039% | 2.4% | 2014 |
| NLNK@2011-11-11 | NLNK | 0.038% | 2.3% | 1049 |
| MSTR@2004-01-02 | MSTR | -0.036% | -2.2% | 2517 |
| MYOK@2015-10-29 |  | -0.036% | -2.2% | 797 |
| ZONA@2004-01-02 | RPRX | 0.035% | 2.1% | 674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00466 | -62.9% | 0.2929% | 1.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00170 | 172.2% | -0.2924% | -1.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00252 | 106.0% | -0.2673% | -1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00185 | 134.8% | -0.2501% | -1.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00276 | -81.2% | 0.2238% | 1.4% | yes |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00181 | 109.7% | -0.1982% | -1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00168 | 114.4% | -0.1923% | -1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00199 | 95.2% | -0.1897% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00098 | 193.5% | -0.1892% | -1.2% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.00360 | 51.3% | -0.1846% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: -113% of the gross P&L (20% of the absolute contributions); top 10 names: -33%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.60% against 1.36%).
- Against the market: long side 0.42% a year (Sharpe 0.41), short side 0.96% (Sharpe 0.50; positive = its names lagged the market); long share 30%. Raw: long 8.27%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.70% | 0.55 | 0.39 |
| mid | 48% | 0.66% | 0.58 | 0.34 |
| high | 1% | 0.01% | 0.01 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.081% | -5.9% | 1491 |
| MGNX@2013-10-10 | MGNX | -0.062% | -4.6% | 1742 |
| MSTR@2004-01-02 | MSTR | -0.057% | -4.2% | 2517 |
| ASPS@2009-08-10 | ASPS | -0.052% | -3.8% | 2223 |
| MYOK@2015-10-29 |  | -0.051% | -3.7% | 797 |
| BLDP@2004-01-02 | BLDP | -0.050% | -3.7% | 525 |
| TGH@2007-10-10 | TGH | -0.049% | -3.6% | 2517 |
| BE@2018-07-25 | BE | -0.048% | -3.5% | 547 |
| CVT@2013-08-09 |  | -0.047% | -3.4% | 295 |
| SXC@2011-07-21 | SXC | 0.046% | 3.3% | 1612 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00416 | 193.5% | -0.8050% | -5.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00327 | 230.9% | -0.7556% | -5.5% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00680 | 65.4% | -0.4449% | -3.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00403 | 95.2% | -0.3834% | -2.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00211 | 172.2% | -0.3642% | -2.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00267 | 119.6% | -0.3199% | -2.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00333 | 92.6% | -0.3085% | -2.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00289 | 106.0% | -0.3066% | -2.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00359 | -84.5% | 0.3035% | 2.2% | yes |
| 2020-06-30 | BE@2018-07-25 | BE | -0.00938 | 32.4% | -0.3034% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.07 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **54,644**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
