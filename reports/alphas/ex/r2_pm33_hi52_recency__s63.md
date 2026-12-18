# r2_pm33_hi52_recency__s63

Recency of the 252-session closing high as of t-64 (skip a quarter).

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.18 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.28 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -126% / 13% / 19% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 4.12 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0054 / 3.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.42% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.25 | 0.12 |
| residual Sharpe after momentum and reversal | -0.18 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.24 |
| rank IC x 100 | 0.57 | 0.79 |
| IC t-stat | 4.12 | 4.21 |
| P&L t-stat, gross, unsmoothed | 0.85 | 0.39 |
| Sharpe, gross, best-net half-life | 0.26 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.26 | **-0.18** | 0.54 | 0.04 | 0.71 |
| unsmoothed (h0) | 0.25 | -0.34 | 0.56 | 0.05 | 0.81 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.07 | 0.13 | 0.02 | -0.03 | -0.01 | 0.81 | -0.06 | 0.50 | 0.07 | -0.36 | -0.36 | -0.23 | -0.27 | 0.29 | 0.74 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.25 | -0.56% | 1.01% | 8.0% |
| 2 | -0.09 | 0.22 | -0.25% | 0.62% | 4.9% |
| 5 | -0.07 | 0.20 | -0.19% | 0.50% | 3.9% |
| 10 | -0.06 | 0.18 | -0.18% | 0.42% | 3.4% |
| 20 | -0.06 | 0.16 | -0.16% | 0.37% | 2.9% |
| 40 | 0.00 | 0.20 | 0.01% | 0.33% | 2.6% |
| 60 | 0.07 | 0.26 | 0.20% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.57 | 0.57 | 0.57 | 0.55 | 0.54 | 0.54 | 0.54 | 0.53 | 0.52 | 0.53 | 0.53 | 0.52 | 0.52 | 0.53 | 0.52 | 0.53 | 0.52 | 0.53 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 0.01 | -0.28 | 0.58 | 0.02 | 0.01 | -0.28 |
| 2013 | 0.55 | 0.54 | 0.25 | 0.25 | -0.71 | 0.54 | 0.25 |
| 2014 | 0.38 | 0.52 | 0.23 | 0.35 | -0.44 | 0.52 | 0.23 |
| 2015 | 1.23 | 1.48 | 1.30 | 1.28 | 0.90 | 1.48 | 1.30 |
| 2016 | -0.24 | -1.61 | -1.78 | -1.08 | -1.50 | -1.61 | -1.78 |
| 2017 | 0.69 | 1.44 | 1.22 | 1.29 | 0.72 | 1.44 | 1.22 |
| 2018 | 0.66 | -0.23 | -0.43 | 0.19 | -0.34 | -0.23 | -0.43 |
| 2019 | 0.35 | -0.45 | -0.63 | -0.61 | -0.95 | -0.45 | -0.63 |
| 2020 | 0.62 | 0.51 | 0.35 | 0.01 | -0.24 | 0.51 | 0.35 |
| 2021 | 0.94 | 0.67 | 0.51 | 0.60 | 0.14 | 0.67 | 0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.26

- Top 1% of name-days: -126% of the gross P&L (13% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.82% against 0.76%).
- Against the market: long side 0.33% a year (Sharpe 0.19), short side 0.42% (Sharpe 0.30; positive = its names lagged the market); long share 44%. Raw: long 8.20%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.04% | 0.04 | 0.34 |
| mid | 83% | 0.64% | 0.46 | 0.34 |
| high | 12% | 0.09% | 0.07 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.046% | 6.0% | 2014 |
| AXSM@2015-11-19 | AXSM | 0.042% | 5.5% | 695 |
| SGRY@2015-10-01 | SGRY | 0.040% | 5.2% | 464 |
| MOXC@2016-11-15 | MOXC | -0.035% | -4.6% | 85 |
| FATE@2013-10-01 | FATE | 0.033% | 4.3% | 775 |
| AMC@2013-12-18 | AMC | -0.033% | -4.3% | 1491 |
| TREE@2008-08-21 | TREE | 0.029% | 3.8% | 1742 |
| GME@2004-01-02 | GME | -0.028% | -3.7% | 2285 |
| AR@2013-10-10 | AR | 0.028% | 3.6% | 1447 |
| AEGR@2010-10-22 | AEGR | 0.027% | 3.5% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00126 | 281.1% | 0.3532% | 4.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00143 | 145.0% | 0.2079% | 2.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00099 | 199.7% | -0.1985% | -2.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00090 | 170.8% | -0.1541% | -2.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00191 | 70.5% | 0.1350% | 1.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00149 | 87.3% | 0.1297% | 1.7% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00153 | 78.7% | 0.1202% | 1.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00137 | 85.3% | -0.1165% | -1.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00118 | 95.9% | 0.1130% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00047 | 230.9% | -0.1093% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: -95% of the gross P&L (12% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.70% against 0.70%).
- Against the market: long side 0.51% a year (Sharpe 0.29), short side 0.19% (Sharpe 0.15; positive = its names lagged the market); long share 73%. Raw: long 8.37%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.05% | 0.05 | 0.34 |
| mid | 88% | 0.61% | 0.49 | 0.34 |
| high | 6% | 0.04% | 0.03 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.034% | 4.8% | 695 |
| SIG@2004-11-16 | SIG | 0.032% | 4.6% | 2517 |
| FSLR@2006-11-17 | FSLR | -0.031% | -4.5% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.030% | 4.4% | 2517 |
| CD@2004-01-02 | CAR | 0.030% | 4.3% | 2517 |
| SODA@2010-11-03 |  | 0.029% | 4.2% | 1761 |
| ZGNX@2010-11-23 | ZGNX | 0.028% | 4.0% | 1574 |
| IMMU@2004-01-02 |  | 0.027% | 3.9% | 926 |
| GPAC@2015-10-29 | PRPL | 0.026% | 3.8% | 442 |
| FATE@2013-10-01 | FATE | 0.026% | 3.7% | 775 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00126 | 172.2% | 0.2171% | 3.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00065 | 281.1% | 0.1837% | 2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00070 | 230.9% | -0.1607% | -2.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1364% | 2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00065 | 199.7% | -0.1303% | -1.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00145 | 87.3% | 0.1270% | 1.8% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00169 | -73.9% | -0.1252% | -1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00074 | 168.1% | -0.1251% | -1.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00099 | 112.4% | -0.1115% | -1.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00095 | 112.2% | 0.1068% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.55 | 0.72 |

## Trials

Trials in this window, every evaluation counted: **28,310**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
