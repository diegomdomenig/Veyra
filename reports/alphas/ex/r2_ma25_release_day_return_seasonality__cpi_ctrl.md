# r2_ma25_release_day_return_seasonality__cpi_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (the main on CPI eves only).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.07 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.25 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 11% / 12% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.45 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.56 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / -0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | -0.07 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.16 | -0.17 |
| residual Sharpe after momentum and reversal | 0.07 | -0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | -0.07 |
| rank IC x 100 | 0.21 | 0.18 |
| IC t-stat | 2.45 | 1.72 |
| P&L t-stat, gross, unsmoothed | 0.56 | -0.57 |
| Sharpe, gross, best-net half-life | 0.26 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.30 |
| best-net half-life | 2 | 2 |
| style R² | 0.51 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.26 | **0.07** | 0.26 | -0.02 | 0.41 |
| unsmoothed (h0) | 0.16 | -0.02 | 0.22 | -0.03 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.19 | 0.25 | 0.05 | -0.03 | 0.07 | 0.60 | 0.04 | 0.38 | 0.08 | -0.32 | -0.37 | -0.26 | -0.32 | 0.35 | 0.51 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.62 | 0.16 | -4.53% | 4.62% | 36.7% |
| 2 | -0.06 | 0.26 | -0.10% | 0.33% | 2.6% |
| 5 | -0.06 | 0.23 | -0.12% | 0.30% | 2.4% |
| 10 | -0.08 | 0.21 | -0.14% | 0.28% | 2.2% |
| 20 | -0.09 | 0.20 | -0.15% | 0.26% | 2.0% |
| 40 | -0.12 | 0.17 | -0.20% | 0.25% | 1.9% |
| 60 | -0.16 | 0.14 | -0.26% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.19 | 0.16 | 0.18 | 0.17 | 0.27 | 0.29 | 0.20 | 0.22 | 0.22 | 0.21 | 0.22 | 0.24 | 0.22 | 0.10 | 0.15 | 0.19 | 0.27 | 0.23 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | -0.75 | -1.31 | -1.42 | -6.15 | -0.75 | -1.31 |
| 2013 | -0.07 | -1.27 | -1.93 | -0.76 | -6.29 | -1.27 | -1.93 |
| 2014 | 0.08 | -0.76 | -1.39 | -0.34 | -5.81 | -0.76 | -1.39 |
| 2015 | 0.53 | 1.59 | 1.17 | 1.37 | -2.78 | 1.59 | 1.17 |
| 2016 | -0.14 | -0.94 | -1.30 | -0.91 | -4.00 | -0.94 | -1.30 |
| 2017 | 0.39 | 0.75 | 0.35 | -0.15 | -3.83 | 0.75 | 0.35 |
| 2018 | 0.46 | 2.02 | 1.60 | 0.94 | -3.03 | 2.02 | 1.60 |
| 2019 | 0.02 | -0.10 | -0.43 | -0.04 | -3.44 | -0.10 | -0.43 |
| 2020 | 0.75 | 0.55 | 0.36 | 0.44 | -0.97 | 0.55 | 0.36 |
| 2021 | 0.33 | 0.32 | 0.10 | 0.81 | -1.28 | 0.32 | 0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.26

- Top 1% of name-days: -8% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.46% against 0.48%).
- Against the market: long side 0.72% a year (Sharpe 0.76), short side -0.24% (Sharpe -0.20; positive = its names lagged the market); long share 149%. Raw: long 8.58%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.23% | 0.31 | 0.32 |
| mid | -30% | -0.14% | -0.15 | 0.33 |
| high | 81% | 0.39% | 0.44 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRGP@2010-12-07 | TRGP | 0.035% | 7.4% | 2215 |
| ALNY@2004-05-28 | ALNY | -0.035% | -7.4% | 2517 |
| AMC@2013-12-18 | AMC | -0.035% | -7.3% | 1165 |
| NTLA@2016-05-06 | NTLA | 0.033% | 6.9% | 726 |
| MHO@2004-01-02 | MHO | 0.032% | 6.7% | 2517 |
| GME@2004-01-02 | GME | -0.030% | -6.4% | 2285 |
| MGNX@2013-10-10 | MGNX | 0.028% | 6.0% | 1416 |
| ERI@2014-09-22 | CZR | 0.028% | 6.0% | 853 |
| NVAX@2004-01-02 | NVAX | 0.028% | 5.9% | 985 |
| CRC@2014-12-01 | CRC | -0.028% | -5.9% | 618 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00110 | 230.9% | 0.2543% | 5.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00088 | 193.5% | 0.1705% | 3.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00111 | 145.0% | -0.1613% | -3.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00116 | 130.4% | 0.1509% | 3.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00154 | 95.2% | -0.1466% | -3.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00126 | 112.2% | -0.1411% | -3.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00115 | 119.6% | -0.1378% | -2.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00108 | 120.1% | -0.1298% | -2.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00114 | 103.9% | -0.1186% | -2.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00125 | 88.3% | -0.1105% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: -59% of the gross P&L (11% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.27% against 0.28%).
- Against the market: long side 0.53% a year (Sharpe 0.63), short side -0.25% (Sharpe -0.23; positive = its names lagged the market); long share 190%. Raw: long 5.87%, short -5.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.14% | 0.22 | 0.24 |
| mid | -51% | -0.14% | -0.17 | 0.25 |
| high | 99% | 0.27% | 0.35 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.040% | -14.6% | 887 |
| ERI@2014-09-22 | CZR | 0.033% | 11.9% | 642 |
| MGNX@2013-10-10 | MGNX | 0.033% | 11.8% | 1078 |
| NTLA@2016-05-06 | NTLA | 0.031% | 11.1% | 547 |
| PRTA@2012-12-21 | PRTA | 0.028% | 10.3% | 1209 |
| ECPG@2004-01-02 | ECPG | 0.028% | 10.2% | 1916 |
| NVAX@2004-01-02 | NVAX | 0.028% | 10.1% | 750 |
| NBIX@2004-01-02 | NBIX | -0.027% | -9.7% | 1869 |
| MHO@2004-01-02 | MHO | 0.025% | 9.1% | 1916 |
| PLUG@2004-01-02 | PLUG | 0.025% | 9.1% | 286 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00110 | 230.9% | 0.2538% | 9.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00089 | 193.5% | 0.1722% | 6.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00111 | 145.0% | -0.1604% | -5.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00159 | 95.2% | -0.1511% | -5.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00116 | 130.4% | 0.1510% | 5.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00126 | 112.2% | -0.1416% | -5.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00115 | 119.6% | -0.1377% | -5.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00105 | 120.1% | -0.1263% | -4.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00115 | 103.9% | -0.1197% | -4.3% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00125 | 88.3% | -0.1108% | -4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.26 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **52,334**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
