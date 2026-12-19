# r2_ps33_clv_resid__1530

Main on the 15:30 panel: u of t to 15:30, then full days t-1, t-2.

Family PS, catalogue idea PS33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.15** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.11 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.14 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 115% / 12% / 10% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.59 |
| IC t-stat (Newey-West, 10 lags) | -1.70 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -1.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.40 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -1.35 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 9.7% |
| cost-model cost a year | 3.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / 0.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 0.81 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.13 | 0.81 |
| residual Sharpe after momentum and reversal | 1.11 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 0.73 |
| rank IC x 100 | -0.12 | -0.24 |
| IC t-stat | -1.70 | -2.86 |
| P&L t-stat, gross, unsmoothed | 3.12 | 2.37 |
| Sharpe, gross, best-net half-life | 0.26 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.56 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.15 | **1.11** | -0.08 | 0.11 | 0.18 |
| unsmoothed (h0) | 1.13 | 1.06 | -0.04 | 0.07 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.11 | 0.00 | -0.06 | -0.01 | 0.18 | -0.65 | -0.06 | -0.38 | -0.21 | 0.30 | 0.29 | 0.14 | 0.22 | -0.22 | 0.56 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.74 | 1.13 | -9.77% | 10.95% | 86.9% |
| 2 | -3.40 | 1.15 | -4.56% | 5.86% | 46.5% |
| 5 | -1.87 | 0.97 | -2.75% | 3.93% | 31.2% |
| 10 | -1.10 | 0.79 | -1.79% | 2.82% | 22.4% |
| 20 | -0.68 | 0.53 | -1.27% | 2.01% | 16.0% |
| 40 | -0.43 | 0.35 | -0.94% | 1.46% | 11.5% |
| 60 | -0.37 | 0.26 | -0.86% | 1.23% | 9.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.16 | -0.17 | -0.22 | -0.25 | -0.19 | -0.11 | -0.11 | -0.21 | -0.18 | -0.11 | -0.11 | -0.16 | -0.15 | -0.07 | -0.04 | -0.07 | -0.08 | -0.17 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 2.46 | -2.68 | 2.35 | -8.88 | 1.65 | 0.94 |
| 2013 | -0.68 | 1.89 | -4.48 | 0.08 | -12.01 | 1.65 | 0.73 |
| 2014 | -0.16 | 1.45 | -4.49 | 1.13 | -9.69 | 0.54 | -0.51 |
| 2015 | 0.35 | 1.69 | -2.68 | 2.52 | -6.61 | -0.86 | -1.43 |
| 2016 | 0.12 | 0.72 | -4.24 | 2.26 | -6.52 | 1.00 | 0.25 |
| 2017 | -0.12 | -0.44 | -6.18 | 0.34 | -10.98 | -0.02 | -0.89 |
| 2018 | -0.33 | -0.56 | -5.78 | -1.16 | -11.58 | -1.11 | -1.83 |
| 2019 | 0.14 | 1.90 | -3.14 | 1.37 | -8.55 | 0.83 | 0.14 |
| 2020 | -0.14 | 1.08 | -1.77 | 1.55 | -4.03 | -0.48 | -0.90 |
| 2021 | -0.31 | 1.56 | -2.44 | 0.66 | -6.87 | 0.64 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.15

- Top 1% of name-days: 115% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 1.49% against 1.54%).
- Against the market: long side 0.80% a year (Sharpe 1.07), short side 0.73% (Sharpe 0.92; positive = its names lagged the market); long share 52%. Raw: long 8.68%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.49% | 0.61 | 0.34 |
| mid | 15% | 0.23% | 0.28 | 0.34 |
| high | 54% | 0.83% | 1.12 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.086% | 5.6% | 2285 |
| AVII@2004-01-02 | SRPT | -0.055% | -3.6% | 2328 |
| ICPT@2012-10-11 | ICPT | 0.035% | 2.2% | 2014 |
| STRP@2013-08-01 |  | -0.032% | -2.1% | 565 |
| RETA@2016-05-26 | RETA | 0.032% | 2.1% | 838 |
| OSTK@2004-01-02 | OSTK | 0.031% | 2.0% | 2181 |
| LL@2007-11-09 | LL | 0.029% | 1.9% | 2075 |
| ERI@2014-09-22 | CZR | 0.027% | 1.8% | 1177 |
| EGRX@2014-02-12 | EGRX | -0.027% | -1.7% | 1680 |
| ALKS@2004-01-02 | ALKS | 0.026% | 1.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00149 | 199.7% | -0.2972% | -1.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00200 | 134.8% | 0.2703% | 1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00163 | 151.2% | -0.2469% | -1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00089 | 170.8% | -0.1525% | -1.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00163 | 92.7% | 0.1516% | 1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00046 | 281.1% | 0.1289% | 0.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00178 | 67.9% | 0.1206% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00084 | 130.0% | 0.1088% | 0.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00124 | 87.3% | 0.1084% | 0.7% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00139 | 77.5% | -0.1079% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.13

- Top 1% of name-days: 94% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 1.32% against 1.43%).
- Against the market: long side 0.61% a year (Sharpe 0.85), short side 0.83% (Sharpe 1.09; positive = its names lagged the market); long share 42%. Raw: long 8.49%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.81% | 1.08 | 0.33 |
| mid | 11% | 0.16% | 0.22 | 0.34 |
| high | 32% | 0.46% | 0.67 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.071% | 5.0% | 2285 |
| ICPT@2012-10-11 | ICPT | 0.046% | 3.2% | 2013 |
| RETA@2016-05-26 | RETA | 0.034% | 2.4% | 837 |
| LL@2007-11-09 | LL | 0.031% | 2.1% | 2075 |
| INSM@2004-01-02 | INSM | 0.031% | 2.1% | 2054 |
| STRA@2004-01-02 | STRA | -0.029% | -2.0% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.029% | 2.0% | 1951 |
| AVII@2004-01-02 | SRPT | -0.029% | -2.0% | 2327 |
| TPX@2004-01-02 | TPX | -0.029% | -2.0% | 2517 |
| OSTK@2004-01-02 | OSTK | 0.025% | 1.8% | 2180 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00164 | 134.8% | 0.2215% | 1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00124 | 170.8% | -0.2116% | -1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00074 | 281.1% | 0.2080% | 1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00084 | 199.7% | -0.1671% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00109 | 151.2% | -0.1653% | -1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00052 | 295.4% | 0.1523% | 1.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00152 | 92.7% | 0.1407% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00080 | 171.6% | 0.1381% | 1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00123 | 95.2% | -0.1167% | -0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00107 | 108.0% | -0.1152% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.27 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **79,998**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
