# r2_ps2_rev_three_leg__leg_c

Diagnostic: minus the VWAP -> close leg alone, 2^(-j/2) over the 3 newest days (close panel, d = t-1).

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.35** |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.21 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.38 / 1.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.72 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.74 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.08 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -1.30 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 15.6% |
| cost-model cost a year | 5.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / 0.75% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.35 | 1.09 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.17 | 0.76 |
| residual Sharpe after momentum and reversal | 1.21 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 1.38 | 1.12 |
| rank IC x 100 | 0.08 | 0.11 |
| IC t-stat | 0.72 | 0.72 |
| P&L t-stat, gross, unsmoothed | 2.74 | 2.02 |
| Sharpe, gross, best-net half-life | 0.79 | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.02 |
| best-net half-life | 20 | 10 |
| style R² | 0.52 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.35 | **1.21** | -0.03 | 0.51 | 0.60 |
| unsmoothed (h0) | 1.17 | 0.89 | -0.03 | 0.43 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.28 | 0.03 | -0.11 | 0.05 | 0.29 | -0.37 | -0.51 | -0.18 | -0.22 | 0.19 | 0.29 | 0.22 | 0.21 | -0.08 | 0.52 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.03 | 1.17 | -7.53% | 10.17% | 80.7% |
| 2 | -1.08 | 1.35 | -2.65% | 5.69% | 45.2% |
| 5 | -0.41 | 1.27 | -1.00% | 3.85% | 30.6% |
| 10 | -0.14 | 1.09 | -0.34% | 2.77% | 22.0% |
| 20 | -0.08 | 0.79 | -0.20% | 1.97% | 15.6% |
| 40 | -0.13 | 0.49 | -0.34% | 1.42% | 11.2% |
| 60 | -0.16 | 0.35 | -0.46% | 1.19% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.05 | -0.03 | 0.02 | 0.10 | -0.11 | -0.08 | -0.10 | 0.05 | 0.20 | 0.11 | 0.07 | 0.04 | 0.05 | 0.00 | -0.04 | -0.02 | -0.18 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 1.56 | -2.43 | 2.56 | -4.68 | 1.67 | 0.49 |
| 2013 | 0.24 | 2.54 | -2.61 | 2.74 | -6.07 | 0.86 | -0.78 |
| 2014 | -0.26 | 0.75 | -2.50 | -0.63 | -6.60 | 0.23 | -0.96 |
| 2015 | 0.60 | 1.97 | -1.07 | 2.28 | -3.36 | -0.41 | -1.27 |
| 2016 | -0.27 | 0.54 | -2.69 | 0.89 | -4.44 | 0.39 | -0.91 |
| 2017 | 0.29 | 1.04 | -2.70 | 1.30 | -5.69 | 0.39 | -0.74 |
| 2018 | 0.01 | 0.04 | -3.97 | 0.70 | -6.24 | -0.50 | -1.61 |
| 2019 | -0.44 | 0.60 | -2.97 | -0.74 | -7.47 | 1.80 | 0.74 |
| 2020 | 0.62 | 2.48 | 1.36 | 2.58 | 0.69 | 1.31 | 0.85 |
| 2021 | -0.39 | 1.84 | -0.30 | 0.34 | -3.25 | 1.89 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.35

- Top 1% of name-days: 67% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.38 (return a year 3.26% against 3.29%).
- Against the market: long side 1.94% a year (Sharpe 1.42), short side 1.35% (Sharpe 1.12; positive = its names lagged the market); long share 59%. Raw: long 9.82%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.92% | 0.79 | 0.34 |
| mid | 44% | 1.45% | 1.28 | 0.34 |
| high | 28% | 0.91% | 0.83 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.050% | -1.5% | 2328 |
| CZR@2012-02-08 |  | -0.043% | -1.3% | 1823 |
| PCR@2004-01-02 | TPC | 0.035% | 1.1% | 2517 |
| WRLD@2004-01-02 | WRLD | 0.032% | 1.0% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.030% | -0.9% | 695 |
| LAZ@2005-05-05 | LAZ | 0.029% | 0.9% | 2517 |
| ONCE@2015-01-30 |  | -0.029% | -0.9% | 982 |
| INSM@2004-01-02 | INSM | 0.028% | 0.9% | 2055 |
| CVI@2007-10-23 | CVI | -0.027% | -0.8% | 2517 |
| ECPG@2004-01-02 | ECPG | 0.027% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00146 | 199.7% | -0.2915% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00158 | 171.6% | 0.2714% | 0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00140 | 120.1% | -0.1687% | -0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00072 | 230.9% | 0.1653% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00089 | 170.8% | 0.1524% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00085 | 168.1% | 0.1429% | 0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00096 | 140.1% | 0.1346% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00112 | 119.6% | 0.1341% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00116 | 112.4% | -0.1304% | -0.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00045 | 281.1% | -0.1275% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.17

- Top 1% of name-days: 68% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 2.84% against 2.90%).
- Against the market: long side 1.61% a year (Sharpe 1.14), short side 1.29% (Sharpe 1.07; positive = its names lagged the market); long share 55%. Raw: long 9.49%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.84% | 0.76 | 0.34 |
| mid | 47% | 1.36% | 1.16 | 0.34 |
| high | 24% | 0.70% | 0.64 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CZR@2012-02-08 |  | -0.032% | -1.1% | 1819 |
| GME@2004-01-02 | GME | -0.032% | -1.1% | 2285 |
| AVII@2004-01-02 | SRPT | -0.031% | -1.1% | 2327 |
| PCR@2004-01-02 | TPC | 0.031% | 1.1% | 2517 |
| WTW@2004-01-02 | WW | -0.030% | -1.0% | 2411 |
| LAZ@2005-05-05 | LAZ | 0.030% | 1.0% | 2517 |
| BAS@2005-12-09 | BAS | 0.029% | 1.0% | 1383 |
| FLXN@2014-02-12 |  | 0.028% | 1.0% | 1231 |
| INSM@2004-01-02 | INSM | 0.026% | 0.9% | 2054 |
| SLCA@2012-02-01 | SLCA | 0.026% | 0.9% | 1740 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00104 | 281.1% | -0.2911% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00113 | 193.5% | 0.2188% | 0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00091 | 199.7% | -0.1823% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00125 | 134.8% | 0.1689% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1513% | 0.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00154 | 92.7% | -0.1430% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00106 | 130.4% | -0.1377% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00046 | 295.4% | 0.1350% | 0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00128 | 99.8% | -0.1275% | -0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00074 | 168.1% | 0.1238% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.22 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **76,148**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
