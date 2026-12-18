# r2_xs51_insider_vs_short__ctr_bear_w2_z

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), H) minus w 1[IABS >= k, build > 0] (1 + max(SHT, 0)), z-scored; w = 2, k = 2, H = 40; position inputs where at least half the universe has u (2018 on), flow inputs before.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.09 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.74 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 160% / 22% / 40% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 3.02 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | -0.0031 / -1.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.28 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.56% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.77 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.75 | 0.77 |
| residual Sharpe after momentum and reversal | 1.09 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.75 |
| rank IC x 100 | 0.39 | 0.11 |
| IC t-stat | 3.02 | 1.14 |
| P&L t-stat, gross, unsmoothed | 2.28 | 2.35 |
| Sharpe, gross, best-net half-life | 0.78 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.39 |
| best-net half-life | 40 | 40 |
| style R² | 0.20 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.80 | **1.09** | -0.14 | -0.03 | 0.17 |
| unsmoothed (h0) | 0.75 | 0.99 | -0.13 | -0.05 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.07 | 0.03 | 0.01 | -0.01 | 0.07 | -0.37 | 0.04 | -0.18 | -0.10 | 0.13 | 0.13 | -0.06 | 0.07 | -0.10 | 0.20 | 0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.75 | -0.81% | 1.99% | 15.8% |
| 2 | -0.11 | 0.70 | -0.21% | 1.25% | 9.9% |
| 5 | 0.05 | 0.73 | 0.09% | 0.94% | 7.5% |
| 10 | 0.18 | 0.76 | 0.30% | 0.72% | 5.7% |
| 20 | 0.31 | 0.80 | 0.50% | 0.54% | 4.3% |
| 40 | 0.36 | 0.78 | 0.56% | 0.41% | 3.3% |
| 60 | 0.35 | 0.75 | 0.55% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.38 | 0.42 | 0.41 | 0.43 | 0.38 | 0.37 | 0.40 | 0.40 | 0.40 | 0.41 | 0.43 | 0.43 | 0.37 | 0.33 | 0.35 | 0.31 | 0.35 | 0.35 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.01 | 0.54 | 1.15 | -0.17 | 0.85 | 0.46 |
| 2013 | 0.77 | 1.03 | 0.32 | 1.66 | -0.35 | 0.49 | -0.08 |
| 2014 | 0.80 | -0.28 | -0.83 | 1.30 | -0.26 | -0.64 | -1.13 |
| 2015 | 0.77 | 0.21 | -0.20 | 0.11 | -1.04 | 0.11 | -0.24 |
| 2016 | -0.28 | 1.67 | 1.24 | 0.69 | -0.44 | 1.80 | 1.41 |
| 2017 | 0.11 | 1.56 | 1.07 | 1.99 | 0.64 | 1.09 | 0.66 |
| 2018 | -0.01 | -0.20 | -0.78 | -0.02 | -1.31 | 0.14 | -0.35 |
| 2019 | 0.73 | 2.75 | 2.25 | 2.61 | 1.40 | 2.95 | 2.55 |
| 2020 | 0.28 | 1.24 | 0.80 | 0.92 | 0.17 | 1.47 | 1.05 |
| 2021 | 0.45 | -1.15 | -1.63 | -1.59 | -2.55 | -0.95 | -1.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.80

- Top 1% of name-days: 160% of the gross P&L (22% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.15% against 1.29%).
- Against the market: long side 0.64% a year (Sharpe 0.59), short side 0.66% (Sharpe 0.46; positive = its names lagged the market); long share 49%. Raw: long 8.51%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.92% | 0.74 | 0.31 |
| mid | 10% | 0.13% | 0.11 | 0.32 |
| high | 18% | 0.23% | 0.26 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.104% | 8.1% | 2328 |
| FMI@2013-09-25 |  | -0.080% | -6.2% | 862 |
| MDCO@2004-01-02 |  | 0.073% | 5.6% | 2034 |
| CWH@2016-10-07 | CWH | 0.064% | 4.9% | 1070 |
| AM@2014-11-05 | AM | 0.061% | 4.8% | 589 |
| UPWK@2018-10-03 | UPWK | 0.061% | 4.7% | 568 |
| AXK@2004-01-02 | AXDX | 0.060% | 4.6% | 1302 |
| SGEN@2004-01-02 | SGEN | 0.059% | 4.6% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.059% | 4.6% | 336 |
| TDG@2006-03-15 | TDG | 0.057% | 4.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00494 | 199.7% | 0.9869% | 7.7% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00680 | -48.4% | 0.3294% | 2.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00148 | 193.5% | 0.2871% | 2.2% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | -0.00534 | 48.2% | -0.2573% | -2.0% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00581 | 43.1% | -0.2502% | -1.9% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.00578 | 42.4% | -0.2452% | -1.9% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.00486 | -47.8% | 0.2320% | 1.8% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00441 | -49.8% | -0.2193% | -1.7% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.00601 | -36.0% | -0.2164% | -1.7% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | -0.00525 | 40.0% | -0.2099% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.75

- Top 1% of name-days: 79% of the gross P&L (28% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.43% against 1.43%).
- Against the market: long side 0.62% a year (Sharpe 0.51), short side 0.82% (Sharpe 0.45; positive = its names lagged the market); long share 43%. Raw: long 8.49%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 1.31% | 0.96 | 0.30 |
| mid | 2% | 0.03% | 0.02 | 0.32 |
| high | 6% | 0.09% | 0.08 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | -0.128% | -8.9% | 944 |
| GME@2004-01-02 | GME | -0.113% | -7.9% | 2285 |
| AXK@2004-01-02 | AXDX | 0.098% | 6.8% | 1302 |
| AVII@2004-01-02 | SRPT | 0.090% | 6.3% | 2328 |
| FMI@2013-09-25 |  | -0.086% | -6.0% | 862 |
| RUN@2015-08-05 | RUN | -0.085% | -6.0% | 1300 |
| SGMS@2004-01-02 | SGMS | 0.083% | 5.8% | 2517 |
| REXX@2007-07-25 | REXX | -0.073% | -5.1% | 839 |
| AMC@2013-12-18 | AMC | -0.068% | -4.7% | 1491 |
| Z@2011-07-20 | Z | -0.066% | -4.6% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00392 | 199.7% | 0.7835% | 5.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00529 | 134.8% | -0.7134% | -5.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00528 | 92.7% | -0.4896% | -3.4% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00587 | 67.6% | 0.3969% | 2.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00357 | 95.2% | -0.3403% | -2.4% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | -0.00595 | 48.2% | -0.2864% | -2.0% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00522 | 54.5% | -0.2842% | -2.0% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00586 | -48.4% | 0.2839% | 2.0% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00636 | -44.1% | -0.2805% | -2.0% |  |
| 2020-08-04 | IRTC@2016-10-20 | IRTC | -0.00853 | 32.6% | -0.2785% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.24 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **66,971**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
