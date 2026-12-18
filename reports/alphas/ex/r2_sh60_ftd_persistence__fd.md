# r2_sh60_ftd_persistence__fd

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; fd_42(0.05%) alone, without the newest-date term.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.61 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -92% / 14% / -19% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.80 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 70% |
| event IC (scored names only), mean / t-stat | -0.0089 / -4.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.47% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.19 | 0.07 |
| residual Sharpe after momentum and reversal | 0.61 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.31 |
| rank IC x 100 | -0.07 | 0.22 |
| IC t-stat | -0.80 | 2.26 |
| P&L t-stat, gross, unsmoothed | 0.55 | 0.19 |
| Sharpe, gross, best-net half-life | 0.52 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.61** | -0.07 | -0.02 | 0.02 |
| unsmoothed (h0) | 0.19 | 0.19 | -0.04 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.03 | -0.41 | -0.06 | 0.20 | -0.68 | -0.14 | -0.01 | -0.04 | 0.13 | 0.12 | 0.17 | 0.29 | 0.12 | -0.22 | 0.62 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.19 | -0.61% | 0.70% | 5.6% |
| 2 | -0.26 | 0.21 | -0.48% | 0.61% | 4.9% |
| 5 | -0.19 | 0.24 | -0.35% | 0.54% | 4.3% |
| 10 | -0.09 | 0.29 | -0.18% | 0.49% | 3.9% |
| 20 | 0.06 | 0.39 | 0.13% | 0.44% | 3.5% |
| 40 | 0.19 | 0.48 | 0.43% | 0.39% | 3.1% |
| 60 | 0.25 | 0.52 | 0.59% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.06 | -0.07 | -0.06 | -0.07 | -0.05 | -0.04 | -0.03 | -0.03 | -0.02 | -0.03 | -0.06 | -0.07 | -0.06 | -0.06 | -0.05 | -0.06 | -0.06 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 1.36 | 1.05 | 1.75 | 1.18 | 1.36 | 1.05 |
| 2013 | -0.33 | -0.65 | -1.01 | -0.68 | -1.42 | -0.65 | -1.01 |
| 2014 | 0.04 | 2.52 | 2.19 | 2.38 | 1.71 | 2.52 | 2.19 |
| 2015 | -0.32 | 1.75 | 1.39 | 1.13 | 0.47 | 1.75 | 1.39 |
| 2016 | 0.51 | 2.79 | 2.48 | 1.60 | 1.00 | 2.79 | 2.48 |
| 2017 | -0.18 | 0.25 | -0.07 | 0.17 | -0.40 | 0.25 | -0.07 |
| 2018 | -0.08 | -0.26 | -0.59 | 0.40 | -0.27 | -0.26 | -0.59 |
| 2019 | -0.03 | 0.70 | 0.37 | 0.31 | -0.36 | 0.70 | 0.37 |
| 2020 | -0.44 | -2.15 | -2.36 | -2.77 | -3.17 | -2.15 | -2.36 |
| 2021 | 0.05 | 1.11 | 0.93 | 0.14 | -0.24 | 1.11 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: -92% of the gross P&L (14% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.19% against 1.21%).
- Against the market: long side 0.72% a year (Sharpe 0.64), short side 0.47% (Sharpe 0.24; positive = its names lagged the market); long share 60%. Raw: long 8.58%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 226% | 2.72% | 0.99 | 0.36 |
| mid | -41% | -0.50% | -0.33 | 0.34 |
| high | -84% | -1.02% | -0.68 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.107% | -8.9% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.052% | 4.3% | 1911 |
| SZI@2004-05-12 | XPO | -0.052% | -4.3% | 2370 |
| ICPT@2012-10-11 | ICPT | 0.049% | 4.1% | 2014 |
| GPRO@2014-06-26 | GPRO | 0.048% | 4.0% | 1244 |
| SEDG@2015-03-26 | SEDG | -0.046% | -3.8% | 1449 |
| AVII@2004-01-02 | SRPT | -0.046% | -3.8% | 2328 |
| W@2014-10-02 | W | -0.043% | -3.6% | 1574 |
| LCC@2005-09-27 | AAL | -0.042% | -3.5% | 2516 |
| SHOP@2015-05-21 | SHOP | -0.040% | -3.3% | 1240 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00147 | 281.1% | 0.4125% | 3.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00122 | 295.4% | 0.3594% | 3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00179 | 171.6% | -0.3063% | -2.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00178 | 110.5% | -0.1962% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1779% | -1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00101 | 168.1% | -0.1690% | -1.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00098 | 172.2% | 0.1684% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00072 | 230.9% | 0.1674% | 1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00102 | 151.2% | -0.1548% | -1.3% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00198 | 74.3% | 0.1471% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: -361% of the gross P&L (12% of the absolute contributions); top 10 names: -104%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.36% against 0.34%).
- Against the market: long side 0.21% a year (Sharpe 0.20), short side 0.10% (Sharpe 0.06; positive = its names lagged the market); long share 67%. Raw: long 8.08%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 572% | 1.94% | 0.94 | 0.34 |
| mid | -201% | -0.68% | -0.60 | 0.35 |
| high | -271% | -0.92% | -0.74 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.076% | -22.4% | 2517 |
| AVII@2004-01-02 | SRPT | -0.051% | -15.1% | 2328 |
| SPWRA@2008-09-30 | SPWR | -0.043% | -12.7% | 2331 |
| PANL@2004-01-02 | OLED | -0.040% | -11.8% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.039% | 11.4% | 2014 |
| NVAX@2004-01-02 | NVAX | -0.037% | -10.9% | 985 |
| ITCI@2014-01-31 | ITCI | -0.037% | -10.9% | 1595 |
| W@2014-10-02 | W | -0.037% | -10.9% | 1574 |
| CVNA@2017-04-28 | CVNA | -0.037% | -10.8% | 903 |
| GHQ@2008-03-20 | IRDM | -0.035% | -10.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00117 | 295.4% | 0.3451% | 10.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00131 | 193.5% | -0.2542% | -7.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00085 | 281.1% | 0.2386% | 7.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00107 | 171.6% | -0.1842% | -5.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00069 | 230.9% | 0.1592% | 4.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00091 | 170.8% | 0.1550% | 4.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00099 | 151.2% | -0.1502% | -4.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00075 | 168.1% | -0.1255% | -3.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00109 | 110.5% | -0.1207% | -3.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00080 | 145.0% | -0.1153% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.01 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **71,269**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
