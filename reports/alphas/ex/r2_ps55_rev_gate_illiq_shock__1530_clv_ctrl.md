# r2_ps55_rev_gate_illiq_shock__1530_clv_ctrl

Control: minus today's close location at 15:30 (last trade in the 09:30-15:30 range).

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.04** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.75 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.05 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 89% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 1.77 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.66 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.10 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -1.88 |
| annual return, net of 5 bps | -1.50% |
| daily turnover | 18.3% |
| cost-model cost a year | 6.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 0.36% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 0.59 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.59 | 0.28 |
| residual Sharpe after momentum and reversal | 0.75 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.58 |
| rank IC x 100 | 0.24 | 0.14 |
| IC t-stat | 1.77 | 0.90 |
| P&L t-stat, gross, unsmoothed | 1.66 | 0.84 |
| Sharpe, gross, best-net half-life | 0.34 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.34 |
| best-net half-life | 40 | 60 |
| style R² | 0.66 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.04 | **0.75** | -0.07 | 0.64 | 0.61 |
| unsmoothed (h0) | 0.59 | 0.34 | 0.01 | 0.22 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.29 | 0.10 | -0.13 | 0.05 | 0.28 | -0.53 | -0.47 | -0.21 | -0.31 | 0.26 | 0.32 | 0.18 | 0.21 | -0.11 | 0.66 | -1.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.40 | 0.59 | -15.76% | 16.96% | 134.6% |
| 2 | -2.19 | 1.02 | -6.74% | 9.62% | 76.4% |
| 5 | -1.10 | 1.04 | -3.41% | 6.37% | 50.6% |
| 10 | -0.66 | 0.91 | -2.02% | 4.53% | 36.0% |
| 20 | -0.51 | 0.63 | -1.55% | 3.21% | 25.5% |
| 40 | -0.47 | 0.34 | -1.50% | 2.31% | 18.3% |
| 60 | -0.49 | 0.18 | -1.60% | 1.94% | 15.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | -0.11 | -0.06 | 0.00 | -0.23 | -0.19 | 0.00 | -0.06 | -0.07 | -0.23 | -0.17 | 0.08 | -0.00 | -0.04 | -0.07 | -0.03 | -0.05 | -0.03 | -0.09 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.64 | 2.01 | -2.09 | -1.25 | -13.71 | 2.51 | 1.42 |
| 2013 | -0.45 | 1.58 | -3.37 | -0.70 | -13.88 | 0.66 | -0.76 |
| 2014 | 0.20 | 0.04 | -3.18 | 0.43 | -9.88 | -0.65 | -1.79 |
| 2015 | 0.60 | 1.74 | -1.19 | 1.96 | -7.03 | -0.63 | -1.43 |
| 2016 | 1.05 | 1.64 | -1.40 | 2.65 | -5.62 | 1.22 | 0.10 |
| 2017 | 0.43 | 0.19 | -3.83 | 0.88 | -9.85 | -0.53 | -1.70 |
| 2018 | -0.03 | 0.71 | -2.97 | 0.65 | -10.72 | -1.17 | -2.12 |
| 2019 | 0.59 | 1.18 | -2.08 | 0.41 | -8.19 | 0.91 | -0.11 |
| 2020 | 0.30 | 1.59 | 0.65 | 0.40 | -2.98 | 0.68 | 0.25 |
| 2021 | 0.38 | 0.95 | -0.76 | 0.52 | -4.66 | 0.47 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.04

- Top 1% of name-days: 89% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 3.14% against 3.22%).
- Against the market: long side 1.86% a year (Sharpe 1.12), short side 1.35% (Sharpe 0.86; positive = its names lagged the market); long share 58%. Raw: long 9.73%, short -6.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 1.20% | 0.87 | 0.34 |
| mid | 36% | 1.17% | 0.95 | 0.34 |
| high | 26% | 0.84% | 0.63 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.054% | -1.7% | 565 |
| GME@2004-01-02 | GME | 0.044% | 1.4% | 2285 |
| INSM@2004-01-02 | INSM | 0.035% | 1.1% | 2055 |
| TRGP@2010-12-07 | TRGP | -0.032% | -1.0% | 2517 |
| MBI@2004-01-02 | MBI | -0.032% | -1.0% | 2517 |
| TROX@2012-06-18 | TROX | -0.028% | -0.9% | 1658 |
| BZH@2004-01-02 | BZH | 0.027% | 0.9% | 2307 |
| STMP@2004-01-02 |  | -0.027% | -0.8% | 2466 |
| TGI@2004-01-02 | TGI | 0.027% | 0.8% | 2517 |
| SRNE@2013-10-25 | SRNE | -0.027% | -0.8% | 885 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00263 | 151.2% | -0.3981% | -1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00186 | 199.7% | 0.3711% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00123 | 171.6% | 0.2116% | 0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00122 | 140.1% | 0.1711% | 0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00153 | 110.5% | 0.1686% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00136 | 119.6% | 0.1630% | 0.5% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00376 | -41.2% | -0.1551% | -0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00141 | 103.9% | 0.1467% | 0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00098 | 146.0% | 0.1434% | 0.4% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00238 | -58.4% | -0.1393% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.59

- Top 1% of name-days: 24% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.48% against 1.45%).
- Against the market: long side 0.77% a year (Sharpe 0.59), short side 0.67% (Sharpe 0.51; positive = its names lagged the market); long share 54%. Raw: long 8.66%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 1.32% | 1.15 | 0.33 |
| mid | 12% | 0.17% | 0.15 | 0.34 |
| high | -3% | -0.04% | -0.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | -0.043% | -2.9% | 2185 |
| MBI@2004-01-02 | MBI | -0.040% | -2.8% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.037% | -2.5% | 985 |
| WRLD@2004-01-02 | WRLD | -0.035% | -2.4% | 2480 |
| AVII@2004-01-02 | SRPT | 0.031% | 2.1% | 2327 |
| WTW@2004-01-02 | WW | -0.030% | -2.1% | 2411 |
| GES@2004-01-02 | GES | 0.030% | 2.1% | 2517 |
| STRP@2013-08-01 |  | -0.028% | -2.0% | 564 |
| IGT@2004-01-02 | IGT | 0.028% | 1.9% | 2517 |
| SGMO@2004-01-02 | SGMO | 0.028% | 1.9% | 1808 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00117 | 199.7% | 0.2335% | 1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00122 | 151.2% | -0.1838% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00103 | 170.8% | -0.1756% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00060 | 230.9% | -0.1377% | -1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00127 | 108.0% | 0.1373% | 1.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00148 | 92.6% | 0.1367% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00075 | 168.1% | -0.1259% | -0.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00136 | 92.4% | -0.1253% | -0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00038 | 295.4% | 0.1128% | 0.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00106 | 103.9% | 0.1098% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.09 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **59,250**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
