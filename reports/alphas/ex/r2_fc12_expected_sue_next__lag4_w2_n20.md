# r2_fc12_expected_sue_next__lag4_w2_n20

The lag-four term alone, -sue[3] (clipped +-3), on the main's book: in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names (count rule 20 names), w = 2.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.75 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.74 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 99% / 43% / 41% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 2.53 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0094 / 2.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.98 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -1.90 |
| annual return, net of 5 bps | 1.66% |
| daily turnover | 26.1% |
| cost-model cost a year | 18.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.50% / 1.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 58% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.76 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.63 | 0.47 |
| residual Sharpe after momentum and reversal | 0.75 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.75 |
| rank IC x 100 | 0.17 | 0.15 |
| IC t-stat | 2.53 | 2.04 |
| P&L t-stat, gross, unsmoothed | 1.98 | 1.44 |
| Sharpe, gross, best-net half-life | 0.74 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.34 |
| best-net half-life | 2 | 2 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.74 | **0.75** | 0.06 | -0.08 | 0.00 |
| unsmoothed (h0) | 0.63 | 0.64 | 0.05 | -0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | 0.03 | -0.01 | 0.01 | -0.04 | 0.03 | 0.02 | -0.02 | 0.04 | 0.01 | -0.01 | -0.06 | -0.01 | -0.00 | 0.01 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.63 | -0.98% | 7.03% | 55.8% |
| 2 | 0.24 | 0.74 | 1.66% | 3.28% | 26.1% |
| 5 | -0.20 | 0.55 | -0.62% | 2.11% | 16.7% |
| 10 | -0.21 | 0.51 | -0.46% | 1.38% | 10.9% |
| 20 | -0.45 | 0.08 | -0.81% | 0.71% | 5.7% |
| 40 | -0.73 | -0.27 | -1.17% | 0.49% | 3.9% |
| 60 | -0.77 | -0.34 | -1.23% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.02 | 0.04 | 0.10 | 0.03 | -0.03 | -0.07 | -0.06 | -0.01 | -0.07 | -0.03 | 0.00 | 0.01 | 0.09 | 0.05 | 0.00 | -0.07 | -0.10 | -0.04 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 1.13 | 0.55 | 0.90 | -0.03 | 1.13 | 0.55 |
| 2013 | -0.22 | 0.06 | -0.65 | -1.14 | -2.02 | 0.06 | -0.65 |
| 2014 | 0.14 | -0.12 | -0.82 | -0.04 | -0.86 | -0.12 | -0.82 |
| 2015 | 0.31 | 0.97 | 0.59 | 1.26 | 0.26 | 0.97 | 0.59 |
| 2016 | 0.46 | 2.95 | 2.37 | 2.86 | 2.18 | 2.95 | 2.37 |
| 2017 | 0.39 | 0.93 | 0.27 | 0.66 | 0.05 | 0.93 | 0.27 |
| 2018 | -0.30 | 1.03 | 0.64 | 0.25 | -0.67 | 1.03 | 0.64 |
| 2019 | 0.17 | 0.81 | 0.43 | 0.82 | 0.28 | 0.81 | 0.43 |
| 2020 | 0.02 | -0.26 | -0.82 | -0.07 | -0.82 | -0.26 | -0.82 |
| 2021 | 0.36 | -0.47 | -1.08 | 0.38 | -0.24 | -0.47 | -1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.74

- Top 1% of name-days: 99% of the gross P&L (43% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 5.04% against 5.12%).
- Against the market: long side 3.50% a year (Sharpe 0.64), short side 1.63% (Sharpe 0.29; positive = its names lagged the market); long share 68%. Raw: long 9.26%, short -4.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 2.96% | 0.61 | 0.21 |
| mid | 2% | 0.11% | 0.03 | 0.22 |
| high | 40% | 2.05% | 0.58 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZUMZ@2005-05-06 | ZUMZ | 0.838% | 16.4% | 248 |
| LE@2014-04-07 | LE | 0.481% | 9.4% | 185 |
| MLHR@2004-01-02 | MLHR | 0.396% | 7.7% | 76 |
| PVH@2004-01-02 | PVH | 0.387% | 7.5% | 274 |
| FLXN@2014-02-12 | FLXN | 0.380% | 7.4% | 380 |
| WGO@2004-01-02 | WGO | -0.350% | -6.8% | 411 |
| OXM@2004-01-02 | OXM | -0.317% | -6.2% | 150 |
| CTR@2004-01-02 | CATO | 0.289% | 5.6% | 365 |
| RH@2012-11-02 | RH | -0.277% | -5.4% | 107 |
| CRM@2004-06-23 | CRM | 0.266% | 5.2% | 529 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-11 | ZUMZ@2005-05-06 | ZUMZ | -0.21221 | -32.5% | 6.8874% | 13.5% |  |
| 2020-03-25 | WGO@2004-01-02 | WGO | -0.15194 | 21.1% | -3.2090% | -6.3% |  |
| 2018-03-22 | LE@2014-04-07 | LE | 0.11590 | 26.1% | 3.0264% | 5.9% |  |
| 2018-03-22 | GES@2004-01-02 | GES | 0.09450 | 28.3% | 2.6731% | 5.2% |  |
| 2019-12-10 | CONN@2004-01-02 | CONN | -0.07210 | -33.4% | 2.4094% | 4.7% |  |
| 2019-06-06 | CIEN@2004-01-02 | CIEN | 0.08325 | 26.8% | 2.2297% | 4.4% |  |
| 2019-12-20 | AIR@2004-01-02 | AIR | -0.16176 | 13.6% | -2.1995% | -4.3% |  |
| 2018-03-28 | FRAN@2011-07-22 | FRAN | -0.21537 | 9.6% | -2.0645% | -4.0% |  |
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.06308 | -32.2% | 2.0336% | 4.0% |  |
| 2016-12-22 | RHAT@2004-01-02 | RHT | 0.14128 | -13.9% | -1.9619% | -3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.63

- Top 1% of name-days: 39% of the gross P&L (28% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 6.44% against 6.19%).
- Against the market: long side 2.49% a year (Sharpe 0.33), short side 3.68% (Sharpe 0.45; positive = its names lagged the market); long share 40%. Raw: long 9.75%, short -3.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 1.46% | 0.23 | 0.16 |
| mid | -5% | -0.30% | -0.05 | 0.17 |
| high | 81% | 5.03% | 0.88 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXPR@2010-05-13 | EXPR | 0.696% | 11.3% | 65 |
| RDEN@2004-01-02 | RDEN | -0.562% | -9.1% | 40 |
| PVH@2004-01-02 | PVH | 0.505% | 8.2% | 69 |
| CLDR@2017-04-28 | CLDR | 0.504% | 8.2% | 17 |
| FD@2004-01-02 | M | 0.489% | 7.9% | 102 |
| HQY@2014-07-31 | HQY | 0.488% | 7.9% | 30 |
| ASPS@2009-08-10 | ASPS | -0.450% | -7.3% | 131 |
| FRAN@2011-07-22 | FRAN | 0.449% | 7.3% | 19 |
| GIII@2004-01-02 | GIII | -0.433% | -7.0% | 35 |
| BONT@2004-01-02 | BONT | -0.423% | -6.8% | 25 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-01 | GCO@2004-01-02 | GCO | -0.14869 | -32.8% | 4.8819% | 7.9% |  |
| 2021-12-07 | HQY@2014-07-31 | HQY | -0.19044 | -24.6% | 4.6845% | 7.6% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | -0.10217 | -40.8% | 4.1680% | 6.7% |  |
| 2019-06-06 | CIEN@2004-01-02 | CIEN | 0.13748 | 26.8% | 3.6823% | 6.0% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.07793 | 47.2% | -3.6795% | -6.0% |  |
| 2021-12-07 | AVAV@2007-01-23 | AVAV | 0.13178 | -27.5% | -3.6213% | -5.9% |  |
| 2021-12-08 | LOVE@2018-06-27 | LOVE | -0.16696 | 20.8% | -3.4659% | -5.6% |  |
| 2020-03-25 | WGO@2004-01-02 | WGO | -0.15194 | 21.1% | -3.2090% | -5.2% |  |
| 2014-08-19 | RDEN@2004-01-02 | RDEN | 0.12749 | -23.3% | -2.9645% | -4.8% |  |
| 2020-05-18 | BOOT@2014-10-30 | BOOT | -0.16906 | 17.3% | -2.9267% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.05 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **62,414**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
