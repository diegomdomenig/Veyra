# r2_pa60_ll_dimson_multilag__ctrl_l1_1530_ind

Control: the 15:30 lag-1 term of the industry aggregate alone (b_1 from the lags 1-4 fit x the sic2 leave-one-out return net of market from the close of t-1 to 15:30 of t).

Family PX-A, catalogue idea PA60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.25** |
| Sharpe, gross, unsmoothed | 1.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.26 / 1.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.24 / 1.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 15% / 14% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 4.32 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 4.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.96 |
| Sharpe, net, traded one session later | -1.44 |
| Sharpe, net of the cost model ($100M) | -4.14 |
| annual return, net of 5 bps | -2.10% |
| daily turnover | 16.9% |
| cost-model cost a year | 7.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / -0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.25 | 1.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.25 | 1.03 |
| residual Sharpe after momentum and reversal | 1.26 | 1.06 |
| Sharpe, gross, returns clipped at ±30% | 1.24 | 1.04 |
| rank IC x 100 | 0.26 | 0.31 |
| IC t-stat | 4.32 | 4.12 |
| P&L t-stat, gross, unsmoothed | 3.91 | 3.23 |
| Sharpe, gross, best-net half-life | 0.16 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.23 | -1.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.25 | **1.26** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.25 | 1.26 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | 0.01 | -0.02 | 0.04 | -0.09 | 0.19 | 0.13 | 0.03 | 0.06 | -0.10 | -0.07 | -0.10 | -0.04 | 0.05 | 0.07 | -1.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.96 | 1.25 | -14.26% | 15.79% | 125.3% |
| 2 | -5.75 | 0.96 | -9.01% | 10.25% | 81.3% |
| 5 | -3.94 | 0.61 | -6.19% | 6.90% | 54.8% |
| 10 | -2.86 | 0.48 | -4.44% | 4.94% | 39.2% |
| 20 | -2.01 | 0.38 | -3.16% | 3.51% | 27.8% |
| 40 | -1.48 | 0.22 | -2.42% | 2.52% | 20.0% |
| 60 | -1.23 | 0.16 | -2.10% | 2.13% | 16.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.08 | 0.00 | 0.01 | 0.00 | -0.11 | 0.02 | 0.01 | -0.01 | -0.04 | -0.04 | 0.09 | -0.05 | -0.08 | -0.04 | 0.10 | 0.06 | -0.03 | 0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 2.56 | -10.81 | 2.56 | -10.81 | 0.07 | -1.39 |
| 2013 | 0.38 | 1.62 | -13.86 | 1.62 | -13.86 | -0.78 | -2.72 |
| 2014 | 0.43 | 2.10 | -11.36 | 2.10 | -11.36 | 0.52 | -1.32 |
| 2015 | 0.17 | 1.47 | -9.62 | 1.47 | -9.62 | 0.16 | -1.12 |
| 2016 | 0.31 | 1.15 | -10.55 | 1.15 | -10.55 | -0.36 | -1.99 |
| 2017 | 0.24 | 1.21 | -12.92 | 1.21 | -12.92 | 2.29 | 0.71 |
| 2018 | 0.13 | 1.02 | -13.50 | 1.02 | -13.50 | -0.31 | -1.88 |
| 2019 | 0.01 | 0.84 | -11.21 | 0.84 | -11.21 | -0.04 | -1.56 |
| 2020 | 0.31 | 1.20 | -5.27 | 1.20 | -5.27 | -0.17 | -1.09 |
| 2021 | 0.27 | 0.32 | -11.28 | 0.32 | -11.28 | 0.45 | -0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.25

- Top 1% of name-days: 39% of the gross P&L (15% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 1.69% against 1.77%).
- Against the market: long side 1.50% a year (Sharpe 1.37), short side 0.27% (Sharpe 0.24; positive = its names lagged the market); long share 85%. Raw: long 9.38%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.92% | 0.89 | 0.34 |
| mid | 27% | 0.47% | 0.53 | 0.32 |
| high | 21% | 0.38% | 0.47 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GCO@2004-01-02 | GCO | 0.052% | 2.9% | 2517 |
| SWN@2004-01-02 | SWN | 0.046% | 2.6% | 1702 |
| AVII@2004-01-02 | SRPT | -0.042% | -2.4% | 2189 |
| INGN@2014-02-14 | INGN | 0.042% | 2.4% | 1484 |
| SYRG@2011-07-27 | SRCI | 0.038% | 2.2% | 1021 |
| IRWD@2010-02-03 | IRWD | 0.038% | 2.1% | 2449 |
| TLRY@2018-07-19 | TLRY | -0.037% | -2.1% | 457 |
| LE@2014-04-07 | LE | 0.036% | 2.1% | 1569 |
| PRIM@2008-08-04 | PRIM | 0.036% | 2.0% | 1609 |
| CPS@2013-10-17 | CPS | 0.036% | 2.0% | 1296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00121 | 170.8% | -0.2065% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00086 | 230.9% | 0.1979% | 1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00115 | 168.1% | -0.1938% | -1.1% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00305 | 62.5% | -0.1904% | -1.1% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | 0.00374 | 46.3% | 0.1735% | 1.0% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00205 | 84.2% | 0.1727% | 1.0% |  |
| 2020-03-24 | RUTH@2005-08-09 | RUTH | 0.00400 | 43.0% | 0.1718% | 1.0% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.00298 | -57.4% | 0.1711% | 1.0% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | 0.00415 | 41.0% | 0.1702% | 1.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00140 | 114.4% | 0.1605% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.22 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **90,792**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
