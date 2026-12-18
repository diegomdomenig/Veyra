# r2_xs51_insider_vs_short__ctr_bear_z

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), 40) minus 1[IABS >= 2, build > 0] (1 + max(SHT, 0)) (IN1 with the agree-bearish leg); position inputs where at least half the universe has u (2018 on), flow inputs before; z-scored.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.13 / 1.03 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.83 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 165% / 21% / 38% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 3.02 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | -0.0032 / -1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.43 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.56% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.80 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.80 |
| residual Sharpe after momentum and reversal | 1.13 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.77 |
| rank IC x 100 | 0.38 | 0.05 |
| IC t-stat | 3.02 | 0.51 |
| P&L t-stat, gross, unsmoothed | 2.43 | 2.43 |
| Sharpe, gross, best-net half-life | 0.86 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.41 |
| best-net half-life | 40 | 40 |
| style R² | 0.15 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.87 | **1.13** | -0.11 | -0.03 | 0.12 |
| unsmoothed (h0) | 0.80 | 1.03 | -0.10 | -0.05 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.06 | 0.05 | 0.01 | -0.02 | 0.07 | -0.30 | 0.06 | -0.14 | -0.09 | 0.08 | 0.08 | -0.10 | 0.03 | -0.07 | 0.15 | 0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.80 | -0.68% | 1.87% | 14.8% |
| 2 | -0.09 | 0.74 | -0.16% | 1.19% | 9.5% |
| 5 | 0.07 | 0.77 | 0.12% | 0.91% | 7.2% |
| 10 | 0.21 | 0.81 | 0.34% | 0.70% | 5.6% |
| 20 | 0.36 | 0.87 | 0.56% | 0.53% | 4.2% |
| 40 | 0.42 | 0.86 | 0.63% | 0.41% | 3.3% |
| 60 | 0.41 | 0.82 | 0.62% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.37 | 0.40 | 0.39 | 0.41 | 0.36 | 0.36 | 0.40 | 0.39 | 0.41 | 0.42 | 0.44 | 0.45 | 0.40 | 0.37 | 0.38 | 0.35 | 0.39 | 0.41 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 1.12 | 0.65 | 1.16 | -0.12 | 0.95 | 0.57 |
| 2013 | 0.70 | 0.70 | -0.03 | 1.33 | -0.67 | 0.24 | -0.34 |
| 2014 | 0.82 | -0.22 | -0.80 | 1.11 | -0.45 | -0.51 | -1.02 |
| 2015 | 0.68 | 0.43 | -0.01 | 0.29 | -0.89 | 0.32 | -0.06 |
| 2016 | -0.28 | 1.60 | 1.14 | 0.74 | -0.39 | 1.74 | 1.34 |
| 2017 | 0.12 | 1.62 | 1.11 | 1.99 | 0.62 | 1.14 | 0.69 |
| 2018 | -0.02 | -0.12 | -0.74 | 0.03 | -1.31 | 0.20 | -0.33 |
| 2019 | 0.66 | 2.83 | 2.32 | 2.81 | 1.59 | 3.03 | 2.62 |
| 2020 | 0.22 | 1.64 | 1.18 | 1.26 | 0.51 | 1.80 | 1.37 |
| 2021 | 0.55 | -1.34 | -1.88 | -1.81 | -2.83 | -1.11 | -1.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.87

- Top 1% of name-days: 165% of the gross P&L (21% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.21% against 1.34%).
- Against the market: long side 0.69% a year (Sharpe 0.60), short side 0.66% (Sharpe 0.50; positive = its names lagged the market); long share 51%. Raw: long 8.56%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.97% | 0.78 | 0.31 |
| mid | 11% | 0.14% | 0.12 | 0.31 |
| high | 17% | 0.23% | 0.26 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.109% | 8.2% | 2328 |
| MDCO@2004-01-02 |  | 0.071% | 5.3% | 2034 |
| FMI@2013-09-25 |  | -0.071% | -5.3% | 862 |
| CWH@2016-10-07 | CWH | 0.064% | 4.7% | 1070 |
| UPWK@2018-10-03 | UPWK | 0.059% | 4.4% | 568 |
| BLNK@2018-02-14 | BLNK | 0.057% | 4.3% | 336 |
| TDG@2006-03-15 | TDG | 0.057% | 4.3% | 2517 |
| MNK@2013-07-01 | MNK | 0.056% | 4.2% | 1302 |
| SGEN@2004-01-02 | SGEN | 0.055% | 4.1% | 2517 |
| AM@2014-11-05 | AM | 0.054% | 4.1% | 589 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00542 | 199.7% | 1.0824% | 8.1% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00606 | -48.4% | 0.2937% | 2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00145 | 193.5% | 0.2809% | 2.1% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | -0.00464 | 48.2% | -0.2233% | -1.7% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00445 | -49.8% | -0.2215% | -1.7% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00508 | 43.1% | -0.2187% | -1.6% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.00513 | 42.4% | -0.2176% | -1.6% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.00429 | -47.8% | 0.2049% | 1.5% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.00562 | -36.0% | -0.2025% | -1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00210 | 95.2% | -0.2001% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.80

- Top 1% of name-days: 114% of the gross P&L (26% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.43% against 1.43%).
- Against the market: long side 0.61% a year (Sharpe 0.49), short side 0.84% (Sharpe 0.49; positive = its names lagged the market); long share 42%. Raw: long 8.48%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 1.27% | 0.96 | 0.30 |
| mid | 6% | 0.09% | 0.06 | 0.31 |
| high | 5% | 0.08% | 0.07 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | -0.109% | -7.6% | 944 |
| GME@2004-01-02 | GME | -0.100% | -7.0% | 2285 |
| AVII@2004-01-02 | SRPT | 0.092% | 6.5% | 2328 |
| AXK@2004-01-02 | AXDX | 0.087% | 6.1% | 1302 |
| FMI@2013-09-25 |  | -0.077% | -5.4% | 862 |
| REXX@2007-07-25 | REXX | -0.075% | -5.3% | 839 |
| RUN@2015-08-05 | RUN | -0.073% | -5.1% | 1300 |
| SGMS@2004-01-02 | SGMS | 0.070% | 4.9% | 2517 |
| AMC@2013-12-18 | AMC | -0.063% | -4.4% | 1491 |
| KOD@2018-10-04 | KOD | 0.054% | 3.8% | 504 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00434 | 199.7% | 0.8669% | 6.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00481 | 134.8% | -0.6483% | -4.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00480 | 92.7% | -0.4455% | -3.1% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00514 | 67.6% | 0.3477% | 2.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00341 | 95.2% | -0.3245% | -2.3% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | -0.00533 | 48.2% | -0.2567% | -1.8% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00561 | -44.1% | -0.2473% | -1.7% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00482 | 51.1% | -0.2461% | -1.7% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00506 | -48.4% | 0.2454% | 1.7% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00449 | 54.5% | -0.2444% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.22 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **66,775**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
