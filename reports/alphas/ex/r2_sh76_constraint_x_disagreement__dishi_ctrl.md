# r2_sh76_constraint_x_disagreement__dishi_ctrl

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); Control: -max(DIS, 0) alone (the disagreement hinge, no CI).

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.13** |
| Sharpe, gross, unsmoothed | -0.46 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.01 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.15 / -0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 13% / 22% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.92 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | -0.0063 / -4.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / -0.42% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.52.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.13 | -0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.46 | -0.30 |
| residual Sharpe after momentum and reversal | 0.01 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | -0.15 | 0.01 |
| rank IC x 100 | -0.07 | 0.29 |
| IC t-stat | -0.92 | 2.56 |
| P&L t-stat, gross, unsmoothed | -1.55 | -0.88 |
| Sharpe, gross, best-net half-life | -0.13 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.66 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.13 | **0.01** | -0.01 | -0.08 | 0.03 |
| unsmoothed (h0) | -0.46 | -0.37 | -0.02 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.04 | -0.13 | -0.21 | 0.25 | -0.76 | -0.01 | 0.13 | -0.01 | -0.00 | 0.12 | 0.05 | 0.01 | -0.02 | -0.14 | 0.66 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.54 | -0.46 | -2.33% | 1.39% | 11.0% |
| 2 | -1.08 | -0.37 | -1.66% | 0.83% | 6.6% |
| 5 | -0.89 | -0.31 | -1.40% | 0.65% | 5.2% |
| 10 | -0.80 | -0.31 | -1.30% | 0.55% | 4.4% |
| 20 | -0.68 | -0.27 | -1.19% | 0.47% | 3.7% |
| 40 | -0.53 | -0.19 | -1.00% | 0.39% | 3.1% |
| 60 | -0.44 | -0.13 | -0.86% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.06 | -0.06 | -0.05 | -0.04 | -0.02 | -0.02 | -0.02 | -0.03 | -0.02 | -0.03 | -0.02 | -0.05 | -0.04 | -0.04 | -0.04 | -0.04 | -0.02 | -0.03 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.08 | -0.22 | 0.84 | -0.24 | 0.08 | -0.22 |
| 2013 | 0.15 | 0.65 | 0.31 | 0.47 | -0.76 | 0.65 | 0.31 |
| 2014 | -0.43 | 0.06 | -0.24 | -0.09 | -1.24 | 0.06 | -0.24 |
| 2015 | 0.03 | 1.86 | 1.50 | 0.00 | -1.29 | 1.86 | 1.50 |
| 2016 | 0.12 | 0.23 | -0.15 | 0.14 | -1.16 | 0.23 | -0.15 |
| 2017 | -0.20 | -0.73 | -1.08 | -0.54 | -1.74 | -0.73 | -1.08 |
| 2018 | 0.08 | -0.38 | -0.75 | -0.17 | -1.42 | -0.38 | -0.75 |
| 2019 | 0.11 | 0.47 | 0.07 | -0.48 | -1.89 | 0.47 | 0.07 |
| 2020 | -0.60 | -1.86 | -2.07 | -1.93 | -2.60 | -1.86 | -2.07 |
| 2021 | -0.07 | -0.01 | -0.33 | -1.57 | -2.67 | -0.01 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.13

- Top 1% of name-days: 19% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.28% against -0.26%).
- Against the market: long side 0.11% a year (Sharpe 0.10), short side -0.42% (Sharpe -0.34; positive = its names lagged the market); long share -36%. Raw: long 7.99%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1319% | 3.41% | 0.79 | 0.35 |
| mid | 817% | -2.11% | -0.75 | 0.32 |
| high | 602% | -1.55% | -1.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.053% | -20.4% | 2014 |
| TTWO@2004-01-02 | TTWO | -0.044% | 17.1% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.042% | -16.2% | 2517 |
| DPZ@2004-07-13 | DPZ | -0.036% | 14.0% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.036% | -13.9% | 1762 |
| ONNN@2004-01-02 | ON | -0.036% | 13.8% | 2517 |
| LPX@2004-01-02 | LPX | -0.035% | 13.5% | 2517 |
| CROX@2006-02-08 | CROX | -0.035% | 13.4% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.035% | 13.4% | 1449 |
| FMI@2013-09-25 |  | 0.034% | -13.1% | 862 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00182 | 281.1% | 0.5110% | -19.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00073 | 295.4% | 0.2143% | -8.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00113 | 171.6% | -0.1938% | 7.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00188 | 86.9% | 0.1633% | -6.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00117 | 120.1% | -0.1404% | 5.4% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00190 | 72.5% | 0.1381% | -5.4% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00181 | 74.3% | 0.1349% | -5.2% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00138 | 92.4% | 0.1278% | -5.0% |  |
| 2020-03-17 | LE@2014-04-07 | LE | 0.00204 | 60.2% | 0.1230% | -4.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00069 | 170.8% | -0.1181% | 4.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.46

- Top 1% of name-days: 39% of the gross P&L (11% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe -0.42 (return a year -0.61% against -0.69%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side -0.76% (Sharpe -0.87; positive = its names lagged the market); long share -1%. Raw: long 7.89%, short -8.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -298% | 2.07% | 0.67 | 0.34 |
| mid | 202% | -1.40% | -0.77 | 0.34 |
| high | 196% | -1.36% | -1.20 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.036% | -5.3% | 1595 |
| TTWO@2004-01-02 | TTWO | -0.034% | 4.8% | 2517 |
| DPZ@2004-07-13 | DPZ | -0.031% | 4.5% | 2517 |
| HA@2004-01-02 | HA | -0.030% | 4.4% | 2370 |
| CROX@2006-02-08 | CROX | -0.030% | 4.4% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.030% | -4.4% | 1762 |
| HZNP@2011-07-28 | HZNP | -0.029% | 4.2% | 2016 |
| ICPT@2012-10-11 | ICPT | 0.028% | -4.0% | 2014 |
| EXPE@2005-08-09 | EXPE | -0.027% | 3.9% | 2517 |
| CDLX@2018-02-09 | CDLX | -0.027% | 3.8% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00110 | 281.1% | 0.3081% | -4.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00108 | 193.5% | 0.2090% | -3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00093 | 171.6% | -0.1597% | 2.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00118 | 121.7% | 0.1442% | -2.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00108 | 120.1% | -0.1303% | 1.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00037 | 295.4% | -0.1088% | 1.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00096 | 112.2% | -0.1076% | 1.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00100 | 101.1% | -0.1015% | 1.5% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00136 | -74.4% | -0.1014% | 1.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00084 | 119.6% | 0.1010% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.16 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **79,165**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
