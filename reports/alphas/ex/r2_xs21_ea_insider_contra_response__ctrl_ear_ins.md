# r2_xs21_ea_insider_contra_response__ctrl_ear_ins

Control: the reaction's reversal on the same name-days, x = -EAR2 / sigma63 at every in-window buy (any R), DEC(x, 40).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.16** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.27 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.19 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 376% / 27% / 106% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 1.07 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0024 / -1.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.18 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 0.06% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.19 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.06 | 0.01 |
| residual Sharpe after momentum and reversal | 0.27 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.19 |
| rank IC x 100 | 0.15 | -0.10 |
| IC t-stat | 1.07 | -0.83 |
| P&L t-stat, gross, unsmoothed | -0.18 | 0.03 |
| Sharpe, gross, best-net half-life | 0.16 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.14 |
| best-net half-life | 20 | 20 |
| style R² | 0.20 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.16 | **0.27** | -0.17 | 0.04 | 0.16 |
| unsmoothed (h0) | -0.06 | 0.02 | -0.14 | 0.02 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.13 | -0.17 | -0.03 | 0.05 | -0.01 | -0.36 | -0.08 | -0.12 | -0.09 | 0.19 | 0.18 | 0.18 | 0.21 | -0.16 | 0.20 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | -0.06 | -2.11% | 1.74% | 13.8% |
| 2 | -0.78 | -0.14 | -1.70% | 1.15% | 9.1% |
| 5 | -0.53 | -0.03 | -1.13% | 0.83% | 6.5% |
| 10 | -0.34 | 0.09 | -0.70% | 0.64% | 5.1% |
| 20 | -0.22 | 0.16 | -0.44% | 0.52% | 4.1% |
| 40 | -0.22 | 0.13 | -0.42% | 0.42% | 3.4% |
| 60 | -0.24 | 0.10 | -0.45% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.11 | 0.24 | 0.18 | 0.21 | 0.14 | 0.16 | 0.17 | 0.18 | 0.24 | 0.34 | 0.30 | 0.27 | 0.28 | 0.26 | 0.27 | 0.27 | 0.26 | 0.24 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | -0.20 | -0.68 | -0.47 | -1.43 | -0.20 | -0.68 |
| 2013 | 0.48 | 0.27 | -0.16 | -1.24 | -2.41 | 0.27 | -0.16 |
| 2014 | 0.54 | 0.99 | 0.60 | 1.19 | 0.25 | 0.99 | 0.60 |
| 2015 | 0.19 | -1.71 | -2.14 | -0.71 | -1.62 | -1.71 | -2.14 |
| 2016 | -0.18 | 1.92 | 1.54 | 0.26 | -0.56 | 1.92 | 1.54 |
| 2017 | -0.08 | -0.04 | -0.44 | 0.36 | -0.62 | -0.04 | -0.44 |
| 2018 | -0.48 | 0.05 | -0.34 | -0.50 | -1.51 | 0.05 | -0.34 |
| 2019 | 0.48 | 0.29 | -0.15 | -0.47 | -1.39 | 0.29 | -0.15 |
| 2020 | 0.46 | 0.26 | -0.05 | 0.51 | -0.17 | 0.26 | -0.05 |
| 2021 | -0.15 | -0.34 | -0.66 | -0.05 | -0.87 | -0.34 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.16

- Top 1% of name-days: 376% of the gross P&L (27% of the absolute contributions); top 10 names: 106%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.37% against 0.33%).
- Against the market: long side 0.27% a year (Sharpe 0.11), short side 0.06% (Sharpe 0.03; positive = its names lagged the market); long share 83%. Raw: long 8.15%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -53% | -0.17% | -0.13 | 0.35 |
| mid | 17% | 0.06% | 0.04 | 0.32 |
| high | 136% | 0.45% | 0.42 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.107% | 32.8% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.097% | 29.7% | 336 |
| REXX@2007-07-25 | REXX | 0.083% | 25.5% | 839 |
| GMCR@2004-01-02 |  | -0.072% | -22.1% | 1068 |
| TSO@2004-01-02 |  | 0.066% | 20.1% | 1721 |
| LCI@2004-01-02 | LCI | 0.066% | 20.0% | 1639 |
| JCP@2004-01-02 | JCP | 0.064% | 19.5% | 1385 |
| MYGN@2004-01-02 | MYGN | -0.063% | -19.4% | 2517 |
| X@2004-01-02 | X | 0.063% | 19.4% | 2517 |
| SM@2004-01-02 | SM | -0.063% | -19.2% | 2306 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00547 | 87.7% | 0.4800% | 14.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00441 | 95.1% | 0.4188% | 12.8% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00582 | 62.1% | 0.3613% | 11.1% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00536 | -64.0% | -0.3434% | -10.5% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | 0.00491 | -58.3% | -0.2860% | -8.8% |  |
| 2014-01-16 | AVII@2004-01-02 | SRPT | 0.00705 | 40.1% | 0.2830% | 8.7% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | 0.00712 | 39.7% | 0.2829% | 8.7% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.00633 | -42.0% | -0.2662% | -8.2% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.00447 | -59.5% | -0.2658% | -8.1% |  |
| 2021-08-09 | AXSM@2015-11-19 | AXSM | -0.00569 | -46.5% | 0.2648% | 8.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: -1026% of the gross P&L (35% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.11% against -0.12%).
- Against the market: long side 0.16% a year (Sharpe 0.06), short side -0.28% (Sharpe -0.13; positive = its names lagged the market); long share -135%. Raw: long 7.75%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -300% | 0.37% | 0.24 | 0.34 |
| mid | 322% | -0.40% | -0.27 | 0.31 |
| high | 79% | -0.10% | -0.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.133% | 106.9% | 2274 |
| GMS@2016-05-26 | GMS | -0.110% | 89.0% | 1072 |
| KMI@2011-02-11 | KMI | -0.105% | 84.4% | 2463 |
| PLCE@2004-01-02 | PLCE | 0.101% | -81.7% | 2478 |
| JCP@2004-01-02 | JCP | 0.100% | -80.3% | 1364 |
| OPK@2007-06-13 | OPK | -0.098% | 78.8% | 1305 |
| AMWD@2004-01-02 | AMWD | 0.097% | -78.3% | 1568 |
| FOSL@2004-01-02 | FOSL | 0.095% | -76.6% | 2030 |
| BZH@2004-01-02 | BZH | 0.087% | -70.2% | 2275 |
| BKS@2004-01-02 | BKS | -0.083% | 66.9% | 1631 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-22 | CZR@2012-02-08 | CZR | -0.01712 | -40.6% | 0.6957% | -56.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00668 | 95.1% | 0.6347% | -51.2% |  |
| 2012-04-27 | DECK@2004-01-02 | DECK | 0.01672 | -25.4% | -0.4243% | 34.2% |  |
| 2014-10-20 | KMRT@2004-01-02 | SHLD | 0.01797 | 23.1% | 0.4143% | -33.4% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | 0.01189 | -34.4% | -0.4093% | 33.0% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | 0.01037 | 39.3% | 0.4074% | -32.9% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00633 | 62.1% | 0.3931% | -31.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00261 | 146.0% | -0.3814% | 30.8% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | 0.00952 | 39.7% | 0.3785% | -30.5% |  |
| 2021-08-06 | ACXM@2004-01-02 | RAMP | -0.01625 | 22.3% | -0.3615% | 29.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.16 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **44,200**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
