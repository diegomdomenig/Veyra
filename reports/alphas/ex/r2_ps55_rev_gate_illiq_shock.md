# r2_ps55_rev_gate_illiq_shock

Minus Z_3 to t-1 times (1 + I), I = R(ln S_5/S_63) + R(-av_5): the Abdi-Ranaldo spread and the 5-day volume against their norms (catalogue main).

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.08 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.58 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.04 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 17.6% |
| cost-model cost a year | 5.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.58% / 1.02% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.82 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 0.82 |
| residual Sharpe after momentum and reversal | 0.75 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.85 |
| rank IC x 100 | 0.18 | 0.31 |
| IC t-stat | 1.20 | 1.63 |
| P&L t-stat, gross, unsmoothed | 2.58 | 2.37 |
| Sharpe, gross, best-net half-life | 0.66 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.04 |
| best-net half-life | 20 | 20 |
| style R² | 0.63 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **0.75** | -0.01 | 0.74 | 0.74 |
| unsmoothed (h0) | 1.05 | 0.75 | -0.01 | 0.74 | 0.74 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.37 | 0.02 | -0.12 | 0.07 | 0.24 | -0.44 | -0.54 | -0.14 | -0.32 | 0.22 | 0.32 | 0.23 | 0.23 | -0.09 | 0.63 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.04 | 1.05 | -6.58% | 9.72% | 77.1% |
| 2 | -0.68 | 1.01 | -2.45% | 5.81% | 46.1% |
| 5 | -0.23 | 0.93 | -0.86% | 4.07% | 32.3% |
| 10 | 0.00 | 0.86 | 0.00% | 3.02% | 24.0% |
| 20 | 0.03 | 0.66 | 0.13% | 2.22% | 17.6% |
| 40 | -0.06 | 0.38 | -0.27% | 1.65% | 13.1% |
| 60 | -0.14 | 0.23 | -0.64% | 1.40% | 11.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.09 | -0.03 | -0.12 | -0.05 | 0.04 | -0.13 | -0.18 | -0.13 | 0.05 | 0.20 | 0.07 | -0.07 | -0.11 | -0.05 | 0.05 | 0.04 | 0.07 | -0.12 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.87 | 4.21 | -2.34 | 4.21 | -2.34 | 2.39 | 1.42 |
| 2013 | 0.37 | 2.60 | -5.35 | 2.60 | -5.35 | 0.29 | -0.93 |
| 2014 | -0.07 | -0.29 | -5.21 | -0.29 | -5.21 | -0.60 | -1.36 |
| 2015 | 0.26 | 0.96 | -3.34 | 0.96 | -3.34 | -1.03 | -1.65 |
| 2016 | -0.37 | 0.13 | -4.31 | 0.13 | -4.31 | 1.33 | 0.45 |
| 2017 | 0.28 | 1.21 | -4.23 | 1.21 | -4.23 | 0.79 | -0.18 |
| 2018 | 0.33 | 1.72 | -3.32 | 1.72 | -3.32 | -0.02 | -0.92 |
| 2019 | -0.55 | -0.63 | -5.38 | -0.63 | -5.38 | 1.99 | 1.10 |
| 2020 | 0.80 | 2.30 | 0.94 | 2.30 | 0.94 | 1.03 | 0.74 |
| 2021 | -0.16 | 0.18 | -2.25 | 0.18 | -2.25 | 1.17 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: 50% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 3.37% against 3.38%).
- Against the market: long side 1.94% a year (Sharpe 1.07), short side 1.45% (Sharpe 0.93; positive = its names lagged the market); long share 57%. Raw: long 9.82%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.11% | 0.88 | 0.33 |
| mid | 39% | 1.33% | 0.99 | 0.34 |
| high | 28% | 0.94% | 0.71 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.048% | -1.4% | 2285 |
| SLCA@2012-02-01 | SLCA | 0.031% | 0.9% | 1740 |
| GCO@2004-01-02 | GCO | 0.027% | 0.8% | 2517 |
| VRX@2004-01-02 | BHC | 0.026% | 0.8% | 2517 |
| XONE@2013-02-07 |  | -0.026% | -0.8% | 1185 |
| BAS@2005-12-09 | BAS | 0.025% | 0.7% | 1383 |
| WYNw@2006-07-19 | TNL | 0.025% | 0.7% | 2516 |
| INSM@2004-01-02 | INSM | 0.024% | 0.7% | 2050 |
| CRZO@2004-01-02 |  | 0.024% | 0.7% | 2009 |
| AEOS@2004-01-02 | AEO | 0.024% | 0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00072 | 295.4% | 0.2122% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00073 | 230.9% | -0.1687% | -0.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00094 | 172.2% | 0.1620% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00162 | 95.2% | -0.1543% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00103 | 145.0% | 0.1488% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00086 | 171.6% | 0.1477% | 0.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00109 | 134.8% | -0.1468% | -0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00082 | 168.1% | 0.1384% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00096 | 121.7% | 0.1162% | 0.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00096 | 119.6% | 0.1145% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.21 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **56,380**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
