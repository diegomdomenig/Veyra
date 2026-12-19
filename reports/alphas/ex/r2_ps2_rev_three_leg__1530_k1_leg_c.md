# r2_ps2_rev_three_leg__1530_k1_leg_c

Diagnostic: minus today's VWAP -> 15:30 leg alone, to 15:30 (the purest test of the leg).

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.55 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.96 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 13% / -9% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.17 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.36 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -2.29 |
| annual return, net of 5 bps | -1.74% |
| daily turnover | 19.7% |
| cost-model cost a year | 7.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 0.57% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.59 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.39 | 0.19 |
| residual Sharpe after momentum and reversal | 0.55 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.59 |
| rank IC x 100 | 0.18 | 0.20 |
| IC t-stat | 1.37 | 1.23 |
| P&L t-stat, gross, unsmoothed | 1.17 | 0.62 |
| Sharpe, gross, best-net half-life | 0.36 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.48 |
| best-net half-life | 40 | 60 |
| style R² | 0.58 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.94 | **0.55** | -0.01 | 0.59 | 0.54 |
| unsmoothed (h0) | 0.39 | 0.15 | 0.03 | 0.20 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.28 | 0.18 | -0.14 | 0.04 | 0.31 | -0.36 | -0.55 | -0.13 | -0.27 | 0.18 | 0.27 | 0.13 | 0.16 | -0.03 | 0.58 | -1.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.40 | 0.39 | -16.09% | 16.82% | 133.5% |
| 2 | -2.51 | 0.86 | -7.59% | 9.95% | 78.9% |
| 5 | -1.36 | 0.94 | -4.11% | 6.69% | 53.1% |
| 10 | -0.88 | 0.86 | -2.55% | 4.80% | 38.1% |
| 20 | -0.68 | 0.63 | -1.92% | 3.43% | 27.2% |
| 40 | -0.62 | 0.36 | -1.74% | 2.48% | 19.7% |
| 60 | -0.63 | 0.20 | -1.78% | 2.09% | 16.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | -0.05 | -0.05 | 0.06 | -0.15 | -0.13 | 0.09 | -0.08 | -0.06 | -0.14 | -0.14 | 0.11 | 0.06 | 0.02 | -0.02 | 0.05 | -0.02 | -0.06 | -0.03 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.00 | 0.36 | -3.96 | -2.72 | -14.13 | 1.62 | 0.31 |
| 2013 | -0.45 | 0.62 | -4.58 | -1.09 | -13.53 | 0.51 | -1.22 |
| 2014 | 0.22 | 0.00 | -3.17 | 0.78 | -8.44 | -0.47 | -1.70 |
| 2015 | 0.37 | 1.82 | -1.12 | 0.99 | -7.07 | -0.37 | -1.34 |
| 2016 | 0.69 | 1.30 | -1.92 | 1.63 | -6.11 | 1.01 | -0.41 |
| 2017 | 0.45 | -0.23 | -4.30 | 0.93 | -9.01 | -0.94 | -2.25 |
| 2018 | 0.08 | 0.83 | -3.16 | 1.08 | -9.93 | -0.89 | -2.06 |
| 2019 | 0.72 | 1.69 | -1.84 | 0.73 | -7.95 | 1.05 | -0.25 |
| 2020 | 0.40 | 1.70 | 0.67 | 0.25 | -3.19 | 1.13 | 0.59 |
| 2021 | 0.26 | 1.00 | -0.90 | 0.62 | -4.26 | 0.42 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.94

- Top 1% of name-days: 85% of the gross P&L (13% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.77% against 2.84%).
- Against the market: long side 1.70% a year (Sharpe 1.00), short side 1.14% (Sharpe 0.80; positive = its names lagged the market); long share 60%. Raw: long 9.57%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.75% | 0.55 | 0.34 |
| mid | 46% | 1.32% | 1.04 | 0.34 |
| high | 27% | 0.77% | 0.59 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.045% | -1.6% | 1491 |
| MBI@2004-01-02 | MBI | -0.036% | -1.3% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.034% | -1.2% | 2181 |
| INSM@2004-01-02 | INSM | 0.029% | 1.0% | 2055 |
| STRP@2013-08-01 |  | -0.028% | -1.0% | 565 |
| CIR@2004-01-02 | CIR | -0.028% | -1.0% | 2454 |
| AGS@2018-01-26 | AGS | -0.028% | -1.0% | 253 |
| KMRT@2004-01-02 | SHLD | -0.028% | -1.0% | 1490 |
| TROX@2012-06-18 | TROX | -0.027% | -1.0% | 1658 |
| ALNY@2004-05-28 | ALNY | -0.027% | -0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00171 | 199.7% | 0.3424% | 1.2% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00658 | -41.2% | -0.2710% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00122 | 171.6% | 0.2096% | 0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00191 | 103.9% | 0.1983% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00126 | 151.2% | -0.1912% | -0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00057 | 281.1% | 0.1592% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00107 | 146.0% | 0.1555% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00120 | 119.6% | 0.1436% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00110 | 124.5% | 0.1365% | 0.5% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00231 | -58.4% | -0.1350% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: 16% of the gross P&L (12% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.05% against 0.98%).
- Against the market: long side 0.36% a year (Sharpe 0.26), short side 0.62% (Sharpe 0.50; positive = its names lagged the market); long share 37%. Raw: long 8.25%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 0.71% | 0.62 | 0.33 |
| mid | 25% | 0.25% | 0.21 | 0.34 |
| high | 2% | 0.02% | 0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MBI@2004-01-02 | MBI | -0.036% | -3.7% | 2517 |
| ASPS@2009-08-10 | ASPS | -0.036% | -3.6% | 2185 |
| GES@2004-01-02 | GES | 0.033% | 3.4% | 2517 |
| WRLD@2004-01-02 | WRLD | -0.033% | -3.3% | 2480 |
| WTW@2004-01-02 | WW | -0.030% | -3.1% | 2411 |
| NVAX@2004-01-02 | NVAX | -0.030% | -3.0% | 985 |
| SGMO@2004-01-02 | SGMO | 0.029% | 2.9% | 1808 |
| STRP@2013-08-01 |  | -0.028% | -2.9% | 564 |
| KMRT@2004-01-02 | SHLD | -0.028% | -2.9% | 1490 |
| HIIQ@2013-02-08 |  | -0.028% | -2.9% | 747 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00174 | 134.8% | -0.2346% | -2.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 230.9% | -0.2253% | -2.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00105 | 199.7% | 0.2096% | 2.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00067 | 281.1% | 0.1877% | 1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00104 | 171.6% | -0.1791% | -1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00106 | 168.1% | -0.1778% | -1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00088 | 151.2% | -0.1337% | -1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 130.4% | 0.1278% | 1.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00105 | 120.1% | 0.1257% | 1.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00116 | 108.0% | 0.1253% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.13 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **77,240**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
