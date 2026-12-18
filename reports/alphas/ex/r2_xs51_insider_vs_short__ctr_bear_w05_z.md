# r2_xs51_insider_vs_short__ctr_bear_w05_z

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), H) minus w 1[IABS >= k, build > 0] (1 + max(SHT, 0)), z-scored; w = 0.5, k = 2, H = 40; position inputs where at least half the universe has u (2018 on), flow inputs before.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.11 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.88 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 164% / 21% / 32% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.87 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | -0.0025 / -1.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.51% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.80 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.81 | 0.80 |
| residual Sharpe after momentum and reversal | 1.11 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.77 |
| rank IC x 100 | 0.36 | -0.00 |
| IC t-stat | 2.87 | -0.04 |
| P&L t-stat, gross, unsmoothed | 2.44 | 2.43 |
| Sharpe, gross, best-net half-life | 0.89 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.43 |
| best-net half-life | 60 | 40 |
| style R² | 0.10 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.91 | **1.11** | -0.08 | -0.04 | 0.07 |
| unsmoothed (h0) | 0.81 | 1.01 | -0.07 | -0.06 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | 0.04 | 0.10 | -0.01 | -0.02 | 0.07 | -0.17 | 0.05 | -0.08 | -0.06 | 0.02 | 0.02 | -0.16 | -0.02 | -0.02 | 0.10 | 0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.81 | -0.58% | 1.74% | 13.8% |
| 2 | -0.08 | 0.74 | -0.14% | 1.14% | 9.0% |
| 5 | 0.08 | 0.77 | 0.13% | 0.88% | 7.0% |
| 10 | 0.23 | 0.83 | 0.36% | 0.69% | 5.5% |
| 20 | 0.40 | 0.91 | 0.61% | 0.53% | 4.2% |
| 40 | 0.47 | 0.91 | 0.70% | 0.41% | 3.3% |
| 60 | 0.47 | 0.89 | 0.71% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.34 | 0.37 | 0.37 | 0.38 | 0.34 | 0.35 | 0.39 | 0.38 | 0.40 | 0.40 | 0.43 | 0.45 | 0.42 | 0.40 | 0.42 | 0.40 | 0.43 | 0.44 | 0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 1.27 | 0.81 | 1.26 | 0.05 | 0.89 | 0.54 |
| 2013 | 0.59 | 0.35 | -0.37 | 0.94 | -0.99 | -0.20 | -0.72 |
| 2014 | 0.84 | -0.07 | -0.65 | 0.86 | -0.63 | -0.19 | -0.69 |
| 2015 | 0.64 | 0.55 | 0.09 | 0.49 | -0.68 | 0.30 | -0.08 |
| 2016 | -0.33 | 1.37 | 0.91 | 0.58 | -0.48 | 1.62 | 1.22 |
| 2017 | 0.16 | 1.76 | 1.23 | 2.09 | 0.79 | 1.17 | 0.74 |
| 2018 | -0.05 | -0.01 | -0.64 | 0.04 | -1.30 | 0.38 | -0.11 |
| 2019 | 0.57 | 2.69 | 2.19 | 2.60 | 1.47 | 3.19 | 2.82 |
| 2020 | 0.15 | 1.79 | 1.34 | 1.43 | 0.70 | 1.83 | 1.43 |
| 2021 | 0.64 | -1.36 | -1.91 | -1.79 | -2.82 | -1.01 | -1.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.91

- Top 1% of name-days: 164% of the gross P&L (21% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.26% against 1.38%).
- Against the market: long side 0.79% a year (Sharpe 0.61), short side 0.60% (Sharpe 0.44; positive = its names lagged the market); long share 57%. Raw: long 8.66%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 1.05% | 0.83 | 0.31 |
| mid | 8% | 0.11% | 0.10 | 0.31 |
| high | 16% | 0.23% | 0.25 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.116% | 8.4% | 2328 |
| MDCO@2004-01-02 |  | 0.076% | 5.5% | 2034 |
| CWH@2016-10-07 | CWH | 0.068% | 4.9% | 1070 |
| MNK@2013-07-01 | MNK | 0.065% | 4.7% | 1302 |
| FMI@2013-09-25 |  | -0.063% | -4.6% | 862 |
| UPWK@2018-10-03 | UPWK | 0.061% | 4.4% | 568 |
| TDG@2006-03-15 | TDG | 0.061% | 4.4% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.060% | 4.3% | 336 |
| AXK@2004-01-02 | AXDX | 0.059% | 4.3% | 1302 |
| FAST@2004-01-02 | FAST | -0.054% | -3.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00573 | 199.7% | 1.1435% | 8.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00159 | 193.5% | 0.3083% | 2.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00345 | -81.2% | -0.2801% | -2.0% | yes |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00574 | -48.4% | 0.2780% | 2.0% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00467 | -49.8% | -0.2324% | -1.7% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.00592 | -36.0% | -0.2132% | -1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00222 | 95.2% | -0.2110% | -1.5% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.00459 | 45.9% | 0.2108% | 1.5% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | -0.00528 | -39.2% | 0.2068% | 1.5% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | -0.00425 | 48.2% | -0.2048% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.81

- Top 1% of name-days: 128% of the gross P&L (26% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.41% against 1.41%).
- Against the market: long side 0.72% a year (Sharpe 0.51), short side 0.70% (Sharpe 0.41; positive = its names lagged the market); long share 51%. Raw: long 8.59%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 1.30% | 0.97 | 0.30 |
| mid | 6% | 0.09% | 0.06 | 0.31 |
| high | 1% | 0.02% | 0.02 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | -0.098% | -7.0% | 944 |
| AVII@2004-01-02 | SRPT | 0.092% | 6.5% | 2328 |
| AXK@2004-01-02 | AXDX | 0.092% | 6.5% | 1302 |
| GME@2004-01-02 | GME | -0.088% | -6.2% | 2285 |
| REXX@2007-07-25 | REXX | -0.075% | -5.4% | 839 |
| RUN@2015-08-05 | RUN | -0.069% | -4.9% | 1300 |
| FMI@2013-09-25 |  | -0.067% | -4.8% | 862 |
| SGMS@2004-01-02 | SGMS | 0.065% | 4.7% | 2517 |
| AMC@2013-12-18 | AMC | -0.064% | -4.6% | 1491 |
| PLCE@2004-01-02 | PLCE | 0.062% | 4.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00427 | 199.7% | 0.8528% | 6.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00434 | 134.8% | -0.5846% | -4.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00434 | 92.7% | -0.4027% | -2.9% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00530 | 67.6% | 0.3581% | 2.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00351 | 95.2% | -0.3345% | -2.4% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00379 | -64.1% | 0.2431% | 1.7% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00546 | -44.1% | -0.2406% | -1.7% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00434 | 54.5% | -0.2363% | -1.7% |  |
| 2017-11-02 | KEM@2010-06-22 | KEM | -0.00662 | -35.6% | 0.2358% | 1.7% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | -0.00478 | 48.2% | -0.2303% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.20 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **67,013**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
