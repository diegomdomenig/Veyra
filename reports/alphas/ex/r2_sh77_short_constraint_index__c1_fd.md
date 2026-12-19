# r2_sh77_short_constraint_index__c1_fd

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; component 1 alone: -xz(fd_42(0.05%)), persistent fails (doubt test).

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.60 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -92% / 14% / -19% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.82 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.46% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.19 | 0.07 |
| residual Sharpe after momentum and reversal | 0.60 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.31 |
| rank IC x 100 | -0.07 | 0.22 |
| IC t-stat | -0.82 | 2.26 |
| P&L t-stat, gross, unsmoothed | 0.54 | 0.18 |
| Sharpe, gross, best-net half-life | 0.52 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.60** | -0.07 | -0.02 | 0.02 |
| unsmoothed (h0) | 0.19 | 0.18 | -0.04 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.03 | -0.41 | -0.06 | 0.20 | -0.68 | -0.14 | -0.01 | -0.04 | 0.13 | 0.12 | 0.17 | 0.29 | 0.12 | -0.22 | 0.62 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.19 | -0.62% | 0.70% | 5.6% |
| 2 | -0.27 | 0.21 | -0.48% | 0.61% | 4.9% |
| 5 | -0.19 | 0.23 | -0.36% | 0.54% | 4.3% |
| 10 | -0.09 | 0.29 | -0.18% | 0.49% | 3.9% |
| 20 | 0.06 | 0.39 | 0.12% | 0.44% | 3.5% |
| 40 | 0.19 | 0.48 | 0.42% | 0.39% | 3.1% |
| 60 | 0.25 | 0.52 | 0.58% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.06 | -0.07 | -0.06 | -0.07 | -0.05 | -0.04 | -0.03 | -0.03 | -0.02 | -0.03 | -0.06 | -0.07 | -0.06 | -0.07 | -0.05 | -0.06 | -0.06 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 1.37 | 1.06 | 1.75 | 1.18 | 1.37 | 1.06 |
| 2013 | -0.33 | -0.66 | -1.02 | -0.68 | -1.42 | -0.66 | -1.02 |
| 2014 | 0.04 | 2.51 | 2.18 | 2.37 | 1.69 | 2.51 | 2.18 |
| 2015 | -0.32 | 1.74 | 1.39 | 1.13 | 0.46 | 1.74 | 1.39 |
| 2016 | 0.51 | 2.79 | 2.48 | 1.59 | 0.99 | 2.79 | 2.48 |
| 2017 | -0.18 | 0.25 | -0.07 | 0.16 | -0.40 | 0.25 | -0.07 |
| 2018 | -0.08 | -0.28 | -0.61 | 0.39 | -0.28 | -0.28 | -0.61 |
| 2019 | -0.03 | 0.69 | 0.36 | 0.30 | -0.37 | 0.69 | 0.36 |
| 2020 | -0.44 | -2.15 | -2.36 | -2.77 | -3.18 | -2.15 | -2.36 |
| 2021 | 0.05 | 1.12 | 0.95 | 0.15 | -0.23 | 1.12 | 0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: -92% of the gross P&L (14% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.18% against 1.20%).
- Against the market: long side 0.72% a year (Sharpe 0.64), short side 0.46% (Sharpe 0.23; positive = its names lagged the market); long share 61%. Raw: long 8.59%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 227% | 2.72% | 0.98 | 0.36 |
| mid | -42% | -0.51% | -0.33 | 0.34 |
| high | -85% | -1.01% | -0.68 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.107% | -8.9% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.052% | 4.4% | 1911 |
| SZI@2004-05-12 | XPO | -0.052% | -4.3% | 2370 |
| ICPT@2012-10-11 | ICPT | 0.049% | 4.1% | 2014 |
| GPRO@2014-06-26 | GPRO | 0.048% | 4.0% | 1244 |
| SEDG@2015-03-26 | SEDG | -0.047% | -3.9% | 1449 |
| AVII@2004-01-02 | SRPT | -0.045% | -3.8% | 2328 |
| W@2014-10-02 | W | -0.043% | -3.6% | 1574 |
| LCC@2005-09-27 | AAL | -0.041% | -3.5% | 2516 |
| SHOP@2015-05-21 | SHOP | -0.040% | -3.4% | 1240 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00147 | 281.1% | 0.4123% | 3.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00122 | 295.4% | 0.3593% | 3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00179 | 171.6% | -0.3065% | -2.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00178 | 110.5% | -0.1964% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1781% | -1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00098 | 172.2% | 0.1684% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00072 | 230.9% | 0.1673% | 1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00098 | 168.1% | -0.1651% | -1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00101 | 151.2% | -0.1533% | -1.3% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00197 | 74.3% | 0.1468% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: -363% of the gross P&L (12% of the absolute contributions); top 10 names: -106%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.35% against 0.33%).
- Against the market: long side 0.21% a year (Sharpe 0.20), short side 0.09% (Sharpe 0.05; positive = its names lagged the market); long share 70%. Raw: long 8.08%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 582% | 1.94% | 0.94 | 0.34 |
| mid | -206% | -0.69% | -0.61 | 0.35 |
| high | -276% | -0.92% | -0.74 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.076% | -22.9% | 2517 |
| AVII@2004-01-02 | SRPT | -0.051% | -15.4% | 2328 |
| SPWRA@2008-09-30 | SPWR | -0.043% | -12.8% | 2331 |
| PANL@2004-01-02 | OLED | -0.040% | -12.1% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.039% | 11.6% | 2014 |
| ITCI@2014-01-31 | ITCI | -0.037% | -11.1% | 1595 |
| W@2014-10-02 | W | -0.037% | -11.1% | 1574 |
| CVNA@2017-04-28 | CVNA | -0.037% | -11.1% | 903 |
| NVAX@2004-01-02 | NVAX | -0.037% | -11.0% | 985 |
| GHQ@2008-03-20 | IRDM | -0.035% | -10.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00117 | 295.4% | 0.3449% | 10.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00131 | 193.5% | -0.2543% | -7.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00085 | 281.1% | 0.2384% | 7.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00107 | 171.6% | -0.1842% | -5.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00069 | 230.9% | 0.1591% | 4.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00091 | 170.8% | 0.1548% | 4.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00098 | 151.2% | -0.1484% | -4.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00078 | 168.1% | -0.1304% | -3.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00109 | 110.5% | -0.1208% | -3.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00120 | 97.6% | -0.1169% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.01 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **75,644**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
