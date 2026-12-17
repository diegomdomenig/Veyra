# r2_ps6_rev_ex_jump__t25

PS6 main with jump threshold |z| > 2.5.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.97 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.16 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.61 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 13.2% |
| cost-model cost a year | 4.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.65% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 0.77 |
| residual Sharpe after momentum and reversal | 0.68 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.78 |
| rank IC x 100 | 0.02 | 0.13 |
| IC t-stat | 0.16 | 0.72 |
| P&L t-stat, gross, unsmoothed | 2.30 | 1.95 |
| Sharpe, gross, best-net half-life | 0.49 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.03 |
| best-net half-life | 20 | 20 |
| style R² | 0.53 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.68** | 0.02 | 0.75 | 0.89 |
| unsmoothed (h0) | 0.94 | 0.68 | 0.02 | 0.75 | 0.89 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.33 | 0.02 | -0.12 | 0.05 | 0.21 | -0.42 | -0.49 | -0.16 | -0.27 | 0.18 | 0.30 | 0.21 | 0.08 | -0.11 | 0.53 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.61 | 0.94 | -4.82% | 7.39% | 58.6% |
| 2 | -0.65 | 0.81 | -1.98% | 4.17% | 33.1% |
| 5 | -0.32 | 0.73 | -0.99% | 2.99% | 23.7% |
| 10 | -0.13 | 0.67 | -0.42% | 2.24% | 17.8% |
| 20 | -0.10 | 0.49 | -0.33% | 1.67% | 13.2% |
| 40 | -0.16 | 0.27 | -0.57% | 1.25% | 9.9% |
| 60 | -0.21 | 0.16 | -0.76% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.04 | 0.00 | -0.07 | -0.11 | -0.10 | -0.08 | -0.04 | 0.02 | 0.12 | 0.07 | 0.04 | -0.00 | -0.07 | -0.08 | -0.08 | -0.16 | -0.17 | -0.18 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 1.93 | -3.38 | 1.93 | -3.38 | 1.54 | 0.57 |
| 2013 | 0.51 | 3.80 | -2.19 | 3.80 | -2.19 | 0.89 | -0.33 |
| 2014 | -0.20 | -0.45 | -4.64 | -0.45 | -4.64 | -0.98 | -1.73 |
| 2015 | -0.17 | 0.65 | -2.97 | 0.65 | -2.97 | -0.88 | -1.50 |
| 2016 | -0.42 | -0.58 | -4.31 | -0.58 | -4.31 | 1.25 | 0.38 |
| 2017 | 0.32 | 1.82 | -2.75 | 1.82 | -2.75 | 1.58 | 0.55 |
| 2018 | -0.00 | 0.46 | -3.67 | 0.46 | -3.67 | -0.58 | -1.43 |
| 2019 | -0.44 | -0.21 | -4.04 | -0.21 | -4.04 | 2.05 | 1.26 |
| 2020 | 0.59 | 2.25 | 1.15 | 2.25 | 1.15 | 0.55 | 0.28 |
| 2021 | 0.05 | 0.48 | -1.74 | 0.48 | -1.74 | 0.95 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 68% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 2.80% against 2.82%).
- Against the market: long side 1.47% a year (Sharpe 0.93), short side 1.35% (Sharpe 0.90; positive = its names lagged the market); long share 52%. Raw: long 9.32%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.51% | 0.42 | 0.34 |
| mid | 44% | 1.24% | 1.00 | 0.34 |
| high | 38% | 1.07% | 0.88 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.034% | -1.2% | 588 |
| GME@2004-01-02 | GME | -0.030% | -1.1% | 2285 |
| ICPT@2004-01-02 | ICPT | -0.029% | -1.0% | 2013 |
| OSTK@2004-01-02 | OSTK | 0.029% | 1.0% | 2180 |
| WFR@2004-01-02 | SUNE | 0.029% | 1.0% | 671 |
| RETA@2016-05-26 | RETA | 0.028% | 1.0% | 837 |
| VRX@2004-01-02 | BHC | 0.027% | 1.0% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.027% | 1.0% | 1913 |
| PTLA@2013-05-22 |  | 0.027% | 1.0% | 1427 |
| GCO@2004-01-02 | GCO | 0.026% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00081 | 281.1% | -0.2276% | -0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00143 | 121.7% | -0.1741% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00161 | 99.8% | -0.1605% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00093 | 171.6% | 0.1596% | 0.6% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00057 | 229.0% | -0.1297% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00090 | 140.1% | 0.1254% | 0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00062 | 199.7% | -0.1236% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00081 | 145.0% | 0.1169% | 0.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00099 | 112.2% | -0.1105% | -0.4% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00175 | -61.9% | 0.1086% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | 0.06 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **2,228**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
