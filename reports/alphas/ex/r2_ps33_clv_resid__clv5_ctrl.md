# r2_ps33_clv_resid__clv5_ctrl

Control: the old clv_5d a session later, minus the 5-day mean close location of t-1 .. t-5.

Family PS, catalogue idea PS33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.16** |
| Sharpe, gross, unsmoothed | 1.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.02 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.20 / 1.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 77% / 12% / -1% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.01 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -1.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.72 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.97 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -1.11 |
| annual return, net of 5 bps | 0.05% |
| daily turnover | 15.6% |
| cost-model cost a year | 4.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.49% / 0.79% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 0.80 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.16 | 0.80 |
| residual Sharpe after momentum and reversal | 1.02 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 1.20 | 0.82 |
| rank IC x 100 | -0.12 | -0.19 |
| IC t-stat | -1.01 | -1.33 |
| P&L t-stat, gross, unsmoothed | 2.72 | 2.02 |
| Sharpe, gross, best-net half-life | 0.86 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | -0.04 |
| best-net half-life | 10 | 20 |
| style R² | 0.54 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.16 | **1.02** | -0.05 | 0.55 | 0.74 |
| unsmoothed (h0) | 1.16 | 1.02 | -0.05 | 0.55 | 0.74 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.29 | 0.01 | -0.12 | 0.04 | 0.30 | -0.37 | -0.50 | -0.16 | -0.26 | 0.19 | 0.28 | 0.21 | 0.23 | -0.08 | 0.54 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.97 | 1.16 | -4.77% | 7.32% | 58.1% |
| 2 | -0.64 | 1.07 | -1.54% | 3.87% | 30.7% |
| 5 | -0.18 | 1.00 | -0.44% | 2.68% | 21.3% |
| 10 | 0.02 | 0.86 | 0.05% | 1.97% | 15.6% |
| 20 | 0.01 | 0.59 | 0.02% | 1.43% | 11.3% |
| 40 | -0.08 | 0.33 | -0.24% | 1.05% | 8.3% |
| 60 | -0.13 | 0.21 | -0.44% | 0.89% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.05 | -0.11 | -0.15 | -0.16 | -0.16 | -0.12 | -0.11 | -0.09 | -0.02 | 0.03 | -0.01 | -0.03 | -0.06 | -0.06 | -0.09 | -0.22 | -0.27 | -0.27 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 1.97 | -3.46 | 1.97 | -3.46 | 1.78 | 0.49 |
| 2013 | -0.04 | 2.62 | -3.93 | 2.62 | -3.93 | 1.01 | -0.53 |
| 2014 | -0.10 | 0.32 | -4.31 | 0.32 | -4.31 | 0.26 | -0.95 |
| 2015 | 0.16 | 1.83 | -2.23 | 1.83 | -2.23 | -0.15 | -1.05 |
| 2016 | -0.75 | -0.56 | -4.93 | -0.56 | -4.93 | 0.20 | -0.97 |
| 2017 | -0.07 | 0.97 | -4.39 | 0.97 | -4.39 | 0.87 | -0.34 |
| 2018 | -0.13 | 0.56 | -4.63 | 0.56 | -4.63 | -0.67 | -1.74 |
| 2019 | -0.24 | 0.19 | -4.62 | 0.19 | -4.62 | 2.01 | 0.98 |
| 2020 | 0.26 | 2.11 | 0.73 | 2.11 | 0.73 | 1.19 | 0.77 |
| 2021 | -0.15 | 1.78 | -0.96 | 1.78 | -0.96 | 2.32 | 1.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.16

- Top 1% of name-days: 77% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 2.81% against 2.80%).
- Against the market: long side 1.55% a year (Sharpe 1.25), short side 1.25% (Sharpe 0.97; positive = its names lagged the market); long share 55%. Raw: long 9.43%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.67% | 0.62 | 0.34 |
| mid | 35% | 0.98% | 0.91 | 0.34 |
| high | 41% | 1.15% | 1.10 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.048% | -1.7% | 2328 |
| PBYI@2012-10-19 | PBYI | -0.044% | -1.6% | 1951 |
| HOLI@2008-08-01 | HOLI | 0.029% | 1.0% | 2390 |
| TGI@2004-01-02 | TGI | 0.029% | 1.0% | 2517 |
| CZR@2012-02-08 |  | -0.028% | -1.0% | 1820 |
| TEX@2004-01-02 | TEX | 0.023% | 0.8% | 2517 |
| STRP@2013-08-01 |  | -0.023% | -0.8% | 565 |
| CVI@2007-10-23 | CVI | -0.023% | -0.8% | 2517 |
| NPO@2004-01-02 | NPO | 0.023% | 0.8% | 2517 |
| GB@2004-01-02 | ITGR | 0.022% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00118 | 295.4% | -0.3480% | -1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00069 | 281.1% | -0.1948% | -0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00086 | 199.7% | -0.1714% | -0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00073 | 230.9% | 0.1693% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00147 | 109.7% | 0.1616% | 0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00127 | 120.1% | -0.1526% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00107 | 140.1% | 0.1504% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00080 | 171.6% | 0.1379% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00109 | 119.6% | 0.1302% | 0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00087 | 121.7% | -0.1060% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.10 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **79,879**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
