# r2_nw19_news_day_momentum__ctrl_mom

Control: z of the sum of the industry-adjusted return over every day of rows t-252 .. t-22 within size half (12-1 momentum on the main's names).

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.30 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -17% / 16% / 38% |
| rank IC (1 session ahead), mean | 0.0090 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 4.41 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0090 / 4.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.45 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 1.73% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.70% / 0.87% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.30 |
| residual Sharpe after momentum and reversal | 0.30 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.24 |
| rank IC x 100 | 0.90 | 0.81 |
| IC t-stat | 4.41 | 3.34 |
| P&L t-stat, gross, unsmoothed | 1.45 | 0.98 |
| Sharpe, gross, best-net half-life | 0.44 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.18 |
| best-net half-life | 5 | 5 |
| style R² | 0.90 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.30** | 1.23 | -0.02 | 0.90 |
| unsmoothed (h0) | 0.44 | 0.30 | 1.23 | -0.02 | 0.90 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.14 | 0.24 | -0.00 | -0.05 | 0.05 | 0.93 | -0.01 | 0.35 | 0.13 | -0.32 | -0.37 | -0.31 | -0.32 | 0.26 | 0.90 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.44 | 1.01% | 1.32% | 10.5% |
| 2 | 0.27 | 0.44 | 1.60% | 0.71% | 5.6% |
| 5 | 0.30 | 0.44 | 1.73% | 0.56% | 4.4% |
| 10 | 0.27 | 0.40 | 1.56% | 0.48% | 3.8% |
| 20 | 0.27 | 0.39 | 1.52% | 0.42% | 3.4% |
| 40 | 0.23 | 0.35 | 1.28% | 0.39% | 3.1% |
| 60 | 0.19 | 0.31 | 1.05% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.90 | 0.89 | 0.90 | 0.89 | 0.89 | 0.89 | 0.89 | 0.88 | 0.87 | 0.85 | 0.86 | 0.86 | 0.85 | 0.84 | 0.83 | 0.84 | 0.84 | 0.83 | 0.83 | 0.83 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.91 | 0.61 | 0.27 | 0.61 | 0.27 | 0.60 | 0.43 |
| 2013 | 0.78 | 0.76 | 0.34 | 0.76 | 0.34 | 0.72 | 0.51 |
| 2014 | 0.74 | 1.19 | 0.76 | 1.19 | 0.76 | 0.77 | 0.55 |
| 2015 | 2.18 | 1.07 | 0.86 | 1.07 | 0.86 | 1.12 | 1.01 |
| 2016 | -0.17 | -1.06 | -1.40 | -1.06 | -1.40 | -1.02 | -1.19 |
| 2017 | 1.01 | 0.54 | 0.22 | 0.54 | 0.22 | 0.41 | 0.24 |
| 2018 | 1.24 | 0.64 | 0.36 | 0.64 | 0.36 | 0.64 | 0.49 |
| 2019 | 0.36 | 0.10 | -0.15 | 0.10 | -0.15 | 0.08 | -0.05 |
| 2020 | 1.13 | 0.48 | 0.31 | 0.48 | 0.31 | 0.57 | 0.48 |
| 2021 | 0.84 | 0.47 | 0.20 | 0.47 | 0.20 | 0.57 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: -17% of the gross P&L (16% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 2.26% against 2.58%).
- Against the market: long side 1.81% a year (Sharpe 0.40), short side 0.81% (Sharpe 0.25; positive = its names lagged the market); long share 69%. Raw: long 9.64%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.19% | -0.15 | 0.15 |
| mid | 47% | 1.21% | 0.52 | 0.33 |
| high | 61% | 1.57% | 0.43 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.125% | 4.8% | 989 |
| SHOP@2015-05-21 | SHOP | 0.111% | 4.3% | 1407 |
| AXSM@2015-11-19 | AXSM | 0.111% | 4.3% | 695 |
| AVII@2004-01-02 | SRPT | 0.103% | 4.0% | 2328 |
| NVDA@2004-01-02 | NVDA | 0.092% | 3.6% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.092% | 3.6% | 903 |
| ARIA@2004-01-02 |  | 0.091% | 3.5% | 1257 |
| CCw@2015-06-19 | CC | 0.085% | 3.3% | 1302 |
| IMMU@2004-01-02 |  | 0.081% | 3.1% | 926 |
| PCYC@2004-01-02 |  | 0.080% | 3.1% | 856 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00396 | 199.7% | 0.7903% | 3.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00390 | 145.0% | 0.5646% | 2.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00363 | 140.1% | 0.5081% | 2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00371 | 130.0% | -0.4824% | -1.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00675 | 68.6% | 0.4631% | 1.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00448 | 98.0% | 0.4390% | 1.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00497 | 87.3% | 0.4337% | 1.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00398 | 103.9% | 0.4136% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00170 | 230.9% | -0.3924% | -1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00373 | 95.2% | 0.3550% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.87 | 1.05 |

## Trials

Trials in this window, every evaluation counted: **70,450**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
