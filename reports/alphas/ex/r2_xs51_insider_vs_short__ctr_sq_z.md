# r2_xs51_insider_vs_short__ctr_sq_z

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), 40) times (1 + 2 max(SHT, 0)), z-scored; position inputs where at least half the universe has u (2018 on), flow inputs before.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.89 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.85 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 174% / 24% / 57% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 0.89 |
| IC t-stat (Newey-West, 10 lags) | 2.95 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0024 / -1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 1.06% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 0.65% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.66 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.68 | 0.63 |
| residual Sharpe after momentum and reversal | 0.89 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.56 |
| rank IC x 100 | 0.45 | -0.07 |
| IC t-stat | 2.95 | -0.59 |
| P&L t-stat, gross, unsmoothed | 2.05 | 1.92 |
| Sharpe, gross, best-net half-life | 0.88 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.88 | **0.89** | 0.08 | -0.04 | 0.04 |
| unsmoothed (h0) | 0.68 | 0.75 | 0.05 | -0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.01 | 0.16 | -0.04 | -0.03 | 0.07 | 0.17 | 0.06 | 0.13 | -0.02 | -0.13 | -0.15 | -0.23 | -0.15 | 0.13 | 0.10 | 0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.68 | -0.09% | 1.35% | 10.7% |
| 2 | 0.06 | 0.63 | 0.13% | 0.97% | 7.7% |
| 5 | 0.15 | 0.65 | 0.32% | 0.79% | 6.3% |
| 10 | 0.28 | 0.72 | 0.57% | 0.64% | 5.1% |
| 20 | 0.44 | 0.82 | 0.87% | 0.50% | 4.0% |
| 40 | 0.53 | 0.87 | 1.02% | 0.40% | 3.2% |
| 60 | 0.56 | 0.88 | 1.06% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.46 | 0.45 | 0.45 | 0.47 | 0.45 | 0.44 | 0.46 | 0.46 | 0.46 | 0.44 | 0.44 | 0.46 | 0.45 | 0.48 | 0.48 | 0.48 | 0.51 | 0.51 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.60 | 0.80 | 0.53 | 1.29 | 0.64 | 0.80 | 0.53 |
| 2013 | 0.30 | -0.56 | -0.95 | -0.77 | -1.66 | -0.56 | -0.95 |
| 2014 | 1.09 | 0.47 | 0.04 | -0.47 | -1.37 | 0.47 | 0.04 |
| 2015 | 0.49 | 0.89 | 0.57 | 0.82 | 0.04 | 0.89 | 0.57 |
| 2016 | -0.30 | 1.37 | 1.03 | -0.09 | -0.72 | 1.37 | 1.03 |
| 2017 | 0.47 | 1.17 | 0.83 | 1.68 | 0.89 | 1.17 | 0.83 |
| 2018 | 0.06 | 0.41 | 0.07 | -0.10 | -0.94 | 0.41 | 0.07 |
| 2019 | 0.29 | 2.51 | 2.22 | 2.17 | 1.45 | 2.51 | 2.22 |
| 2020 | 0.10 | 1.63 | 1.34 | 2.38 | 1.79 | 1.63 | 1.34 |
| 2021 | 1.36 | -0.69 | -1.01 | -0.78 | -1.46 | -0.69 | -1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.88

- Top 1% of name-days: 174% of the gross P&L (24% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.48% against 1.68%).
- Against the market: long side 1.03% a year (Sharpe 0.54), short side 0.65% (Sharpe 0.34; positive = its names lagged the market); long share 61%. Raw: long 8.91%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.86% | 0.53 | 0.32 |
| mid | 4% | 0.07% | 0.05 | 0.31 |
| high | 45% | 0.75% | 0.65 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.183% | 10.9% | 2328 |
| BLNK@2018-02-14 | BLNK | 0.134% | 8.0% | 336 |
| MNK@2013-07-01 | MNK | 0.128% | 7.6% | 1302 |
| OPK@2007-06-13 | OPK | 0.121% | 7.2% | 1321 |
| MDCO@2004-01-02 |  | 0.111% | 6.6% | 2034 |
| ITCI@2014-01-31 | ITCI | 0.100% | 5.9% | 1595 |
| CWH@2016-10-07 | CWH | 0.096% | 5.7% | 1070 |
| TDG@2006-03-15 | TDG | 0.089% | 5.3% | 2517 |
| CAS@2004-01-02 | CAS | -0.088% | -5.3% | 794 |
| UPWK@2018-10-03 | UPWK | 0.086% | 5.1% | 568 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00890 | 199.7% | 1.7769% | 10.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00431 | 193.5% | 0.8342% | 5.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00653 | -81.2% | -0.5302% | -3.2% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00504 | 87.7% | 0.4424% | 2.6% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00832 | 47.8% | -0.3976% | -2.4% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.00684 | -54.9% | 0.3755% | 2.2% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00513 | -64.1% | 0.3293% | 2.0% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.00901 | -36.0% | -0.3243% | -1.9% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00642 | -49.8% | -0.3195% | -1.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00278 | 112.2% | 0.3119% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 155% of the gross P&L (33% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.45% against 1.51%).
- Against the market: long side 0.86% a year (Sharpe 0.35), short side 0.65% (Sharpe 0.28; positive = its names lagged the market); long share 57%. Raw: long 8.74%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 1.28% | 0.76 | 0.31 |
| mid | 7% | 0.11% | 0.06 | 0.30 |
| high | 7% | 0.11% | 0.08 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.134% | 8.9% | 1302 |
| AVII@2004-01-02 | SRPT | 0.132% | 8.8% | 2328 |
| REXX@2007-07-25 | REXX | -0.122% | -8.1% | 839 |
| KOD@2018-10-04 | KOD | 0.106% | 7.0% | 504 |
| ARVN@2018-09-27 | ARVN | 0.100% | 6.6% | 525 |
| MDCO@2004-01-02 |  | 0.093% | 6.2% | 2034 |
| AAOI@2013-09-26 | AAOI | 0.093% | 6.2% | 1553 |
| HIBB@2004-01-02 | HIBB | 0.092% | 6.1% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.091% | -6.0% | 985 |
| AAVL@2014-07-31 | ADVM | -0.088% | -5.9% | 650 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00820 | 199.7% | 1.6373% | 10.9% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.01255 | -62.3% | -0.7817% | -5.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00552 | 95.1% | 0.5248% | 3.5% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00766 | 67.6% | 0.5180% | 3.4% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00985 | -44.1% | -0.4344% | -2.9% |  |
| 2020-07-29 | LTD@2004-01-02 | LB | -0.01075 | 35.4% | -0.3799% | -2.5% |  |
| 2021-05-07 | EPZM@2013-05-31 | EPZM | 0.01637 | 21.7% | 0.3557% | 2.4% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | 0.00994 | 35.7% | 0.3544% | 2.4% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00697 | -49.6% | -0.3456% | -2.3% |  |
| 2013-10-23 | ZONA@2004-01-02 | RPRX | -0.01238 | -27.7% | 0.3434% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.22 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **66,411**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
