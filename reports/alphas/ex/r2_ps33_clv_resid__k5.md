# r2_ps33_clv_resid__k5

Minus u, 2^(-j/2) over the 5 newest full days.

Family PS, catalogue idea PS33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.04** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.94 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.05 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 12% / 11% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -1.14 |
| IC t-stat (Newey-West, 10 lags) | -3.39 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0022 / -3.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.62 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 8.0% |
| cost-model cost a year | 2.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.40% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.04 | 0.70 |
| residual Sharpe after momentum and reversal | 0.94 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.67 |
| rank IC x 100 | -0.22 | -0.33 |
| IC t-stat | -3.39 | -4.06 |
| P&L t-stat, gross, unsmoothed | 2.92 | 2.06 |
| Sharpe, gross, best-net half-life | 0.34 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.04 | **0.94** | -0.06 | 0.11 | 0.17 |
| unsmoothed (h0) | 1.04 | 0.94 | -0.06 | 0.11 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.10 | -0.03 | -0.06 | -0.01 | 0.17 | -0.66 | -0.05 | -0.39 | -0.20 | 0.31 | 0.30 | 0.16 | 0.24 | -0.24 | 0.58 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.62 | 1.04 | -8.01% | 9.03% | 71.6% |
| 2 | -2.86 | 0.79 | -3.74% | 4.52% | 35.9% |
| 5 | -1.56 | 0.77 | -2.22% | 3.07% | 24.4% |
| 10 | -0.86 | 0.72 | -1.35% | 2.23% | 17.7% |
| 20 | -0.48 | 0.55 | -0.87% | 1.61% | 12.8% |
| 40 | -0.26 | 0.42 | -0.55% | 1.18% | 9.4% |
| 60 | -0.22 | 0.34 | -0.48% | 1.00% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.21 | -0.25 | -0.26 | -0.24 | -0.16 | -0.13 | -0.19 | -0.17 | -0.13 | -0.11 | -0.12 | -0.10 | -0.08 | -0.07 | -0.10 | -0.14 | -0.17 | -0.17 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 3.21 | -5.76 | 3.21 | -5.76 | 2.81 | 1.97 |
| 2013 | -0.23 | 2.31 | -8.53 | 2.31 | -8.53 | 2.09 | 1.28 |
| 2014 | 0.06 | 2.18 | -7.24 | 2.18 | -7.24 | 0.77 | -0.11 |
| 2015 | -0.09 | 0.54 | -7.05 | 0.54 | -7.05 | -1.17 | -1.66 |
| 2016 | -0.64 | -0.32 | -8.83 | -0.32 | -8.83 | 1.05 | 0.39 |
| 2017 | -0.40 | -0.18 | -9.62 | -0.18 | -9.62 | -0.18 | -0.91 |
| 2018 | -0.08 | 0.36 | -8.81 | 0.36 | -8.81 | -0.93 | -1.54 |
| 2019 | -0.06 | 0.67 | -8.20 | 0.67 | -8.20 | 0.63 | 0.03 |
| 2020 | -0.22 | 1.08 | -3.69 | 1.08 | -3.69 | -0.34 | -0.71 |
| 2021 | -0.44 | 1.32 | -5.00 | 1.32 | -5.00 | 0.78 | 0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.04

- Top 1% of name-days: 96% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 1.23% against 1.26%).
- Against the market: long side 0.52% a year (Sharpe 0.78), short side 0.75% (Sharpe 1.02; positive = its names lagged the market); long share 41%. Raw: long 8.40%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.24% | 0.32 | 0.34 |
| mid | 17% | 0.22% | 0.30 | 0.33 |
| high | 64% | 0.81% | 1.20 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.053% | 4.2% | 2279 |
| ICPT@2012-10-11 | ICPT | 0.036% | 2.9% | 2010 |
| REGI@2012-01-19 | REGI | -0.029% | -2.3% | 2095 |
| CSTM@2013-05-23 | CSTM | 0.028% | 2.2% | 1693 |
| RETA@2016-05-26 | RETA | 0.027% | 2.2% | 834 |
| ZGNX@2010-11-23 | ZGNX | 0.026% | 2.1% | 1571 |
| FTK@2005-07-27 | FTK | -0.026% | -2.1% | 1447 |
| SPWRA@2008-09-30 | SPWR | 0.023% | 1.8% | 2325 |
| AMHC@2004-01-02 | TVTY | -0.023% | -1.8% | 2517 |
| ERI@2014-09-22 | CZR | 0.022% | 1.8% | 1174 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00082 | 281.1% | 0.2312% | 1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00072 | 295.4% | -0.2115% | -1.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00111 | 130.4% | 0.1450% | 1.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00138 | 92.7% | 0.1282% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00075 | 170.8% | -0.1276% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00084 | 151.2% | -0.1272% | -1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00103 | 121.7% | -0.1253% | -1.0% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00135 | 84.4% | -0.1135% | -0.9% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00143 | 77.5% | -0.1105% | -0.9% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00148 | 69.1% | -0.1024% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.31 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **79,683**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
