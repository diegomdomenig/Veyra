# r2_pa20_midspectrum_pc_flow__tr_nl

__tr without removing the stock's own contribution.

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.18** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.06 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.24 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 12% / 3% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.66 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.10 |
| Sharpe, net, traded one session later | -1.35 |
| Sharpe, net of the cost model ($100M) | -3.44 |
| annual return, net of 5 bps | -2.75% |
| daily turnover | 14.9% |
| cost-model cost a year | 6.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.13% / -0.47% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.18 | -0.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.18 | -0.19 |
| residual Sharpe after momentum and reversal | 0.06 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | -0.24 | -0.24 |
| rank IC x 100 | -0.06 | -0.07 |
| IC t-stat | -0.66 | -0.72 |
| P&L t-stat, gross, unsmoothed | -0.69 | -0.79 |
| Sharpe, gross, best-net half-life | -0.31 | -0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.36 | -1.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.18 | **0.06** | -0.05 | -0.14 | 0.08 |
| unsmoothed (h0) | -0.18 | 0.06 | -0.05 | -0.14 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.13 | -0.02 | 0.02 | -0.07 | -0.10 | 0.15 | 0.28 | -0.02 | 0.07 | -0.04 | -0.08 | 0.01 | -0.03 | 0.03 | 0.12 | -1.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.10 | -0.18 | -12.71% | 12.08% | 95.9% |
| 2 | -4.21 | -0.50 | -9.05% | 7.73% | 61.4% |
| 5 | -3.27 | -0.55 | -6.76% | 5.37% | 42.6% |
| 10 | -2.67 | -0.54 | -5.25% | 3.94% | 31.3% |
| 20 | -2.11 | -0.47 | -4.05% | 2.90% | 23.0% |
| 40 | -1.62 | -0.39 | -3.19% | 2.18% | 17.3% |
| 60 | -1.36 | -0.31 | -2.75% | 1.87% | 14.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.24 | -0.18 | 0.12 | 0.06 | -0.03 | 0.07 | 0.10 | -0.03 | -0.13 | -0.17 | -0.03 | 0.10 | 0.12 | 0.09 | -0.03 | -0.09 | 0.03 | -0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.63 | -9.01 | 0.63 | -9.01 | -1.69 | -3.42 |
| 2013 | -0.11 | -0.39 | -10.25 | -0.39 | -10.25 | 0.76 | -1.05 |
| 2014 | 0.45 | 1.80 | -8.32 | 1.80 | -8.32 | -0.60 | -1.89 |
| 2015 | -0.24 | -1.30 | -8.71 | -1.30 | -8.71 | 0.41 | -0.96 |
| 2016 | 0.05 | -0.45 | -7.90 | -0.45 | -7.90 | -1.15 | -2.61 |
| 2017 | -0.14 | -1.06 | -9.40 | -1.06 | -9.40 | -0.82 | -2.21 |
| 2018 | -0.11 | -0.51 | -9.43 | -0.51 | -9.43 | -0.05 | -1.38 |
| 2019 | 0.17 | 0.12 | -8.13 | 0.12 | -8.13 | 0.24 | -1.00 |
| 2020 | -0.45 | -0.56 | -3.27 | -0.56 | -3.27 | -1.26 | -1.89 |
| 2021 | -0.28 | 0.44 | -4.44 | 0.44 | -4.44 | 0.86 | 0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.18

- Top 1% of name-days: 11% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.47% against -0.38%).
- Against the market: long side -0.44% a year (Sharpe -0.37), short side 0.06% (Sharpe 0.05; positive = its names lagged the market); long share 116%. Raw: long 7.44%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | -0.16% | -0.16 | 0.35 |
| mid | 42% | -0.16% | -0.14 | 0.34 |
| high | 17% | -0.06% | -0.06 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | -0.042% | 11.0% | 848 |
| LPSN@2004-01-02 | LPSN | -0.041% | 10.8% | 2508 |
| SPWRA@2008-09-30 | SPWR | 0.038% | -10.0% | 2221 |
| ASPS@2009-08-10 | ASPS | 0.033% | -8.7% | 2150 |
| PLAY@2014-10-10 | PLAY | 0.032% | -8.4% | 1518 |
| ITMN@2004-01-02 | ITMN | -0.031% | 8.1% | 678 |
| CNX@2004-01-02 | CNX | -0.031% | 8.1% | 1928 |
| AMC@2013-12-18 | AMC | 0.031% | -8.0% | 1374 |
| AVII@2004-01-02 | SRPT | 0.030% | -7.9% | 2248 |
| TDCw@2007-09-12 | TDC | -0.030% | 7.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00104 | 295.4% | 0.3082% | -8.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00129 | 172.2% | -0.2221% | 5.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00100 | 171.6% | 0.1722% | -4.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00163 | 95.2% | 0.1554% | -4.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00063 | 230.9% | 0.1452% | -3.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00093 | 145.0% | -0.1352% | 3.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00126 | 101.1% | -0.1271% | 3.3% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00139 | 88.3% | -0.1226% | 3.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00090 | 130.0% | -0.1167% | 3.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00068 | 170.8% | -0.1166% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.04 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **37,564**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
