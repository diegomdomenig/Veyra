# r2_fc82_early_reporter_nowcast__n5_mkt

__n5 (at least 5 reported peers); neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 22% / 0% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.94 |
| IC t-stat (Newey-West, 10 lags) | 4.68 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0167 / 4.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.63 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -2.50 |
| annual return, net of 5 bps | 1.52% |
| daily turnover | 24.8% |
| cost-model cost a year | 19.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.15% / 2.62% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 53% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.41.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.83 | 0.40 |
| residual Sharpe after momentum and reversal | 0.75 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.46 |
| rank IC x 100 | 0.41 | 0.43 |
| IC t-stat | 4.68 | 4.25 |
| P&L t-stat, gross, unsmoothed | 2.63 | 1.31 |
| Sharpe, gross, best-net half-life | 0.83 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.05 |
| best-net half-life | 0 | 60 |
| style R² | 0.08 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.83 | **0.75** | 0.24 | -0.02 | 0.06 |
| unsmoothed (h0) | 0.83 | 0.75 | 0.24 | -0.02 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | 0.14 | 0.02 | -0.04 | 0.06 | 0.21 | 0.01 | 0.15 | -0.02 | -0.16 | -0.15 | -0.16 | -0.10 | 0.16 | 0.08 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 0.83 | 1.52% | 3.13% | 24.8% |
| 2 | 0.04 | 0.47 | 0.20% | 2.10% | 16.7% |
| 5 | 0.04 | 0.48 | 0.14% | 1.66% | 13.2% |
| 10 | 0.00 | 0.46 | 0.01% | 1.52% | 12.1% |
| 20 | 0.14 | 0.35 | 0.50% | 0.51% | 4.1% |
| 40 | 0.17 | 0.35 | 0.60% | 0.39% | 3.1% |
| 60 | 0.16 | 0.33 | 0.57% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.27 | 0.23 | 0.18 | 0.15 | 0.13 | 0.14 | 0.10 | 0.16 | 0.16 | 0.13 | 0.16 | 0.20 | 0.26 | 0.23 | 0.22 | 0.14 | 0.15 | 0.08 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.26 | 0.48 | 1.26 | 0.48 | 1.26 | 0.48 |
| 2013 | 0.18 | 0.41 | -0.34 | 0.41 | -0.34 | 0.41 | -0.34 |
| 2014 | 0.53 | 0.74 | -0.05 | 0.74 | -0.05 | 0.74 | -0.05 |
| 2015 | 0.19 | 0.36 | -0.16 | 0.36 | -0.16 | 0.36 | -0.16 |
| 2016 | 0.04 | 0.48 | -0.07 | 0.48 | -0.07 | 0.48 | -0.07 |
| 2017 | 0.91 | 2.44 | 1.85 | 2.44 | 1.85 | 2.44 | 1.85 |
| 2018 | 0.85 | 2.55 | 1.95 | 2.55 | 1.95 | 2.55 | 1.95 |
| 2019 | 0.61 | 0.31 | -0.19 | 0.31 | -0.19 | 0.31 | -0.19 |
| 2020 | 0.71 | 0.34 | -0.07 | 0.34 | -0.07 | 0.34 | -0.07 |
| 2021 | 0.01 | 0.20 | -0.34 | 0.20 | -0.34 | 0.20 | -0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.83

- Top 1% of name-days: 30% of the gross P&L (22% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 5.11% against 4.78%).
- Against the market: long side 2.15% a year (Sharpe 0.46), short side 2.62% (Sharpe 0.65; positive = its names lagged the market); long share 45%. Raw: long 6.51%, short -1.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 1.25% | 0.42 | 0.17 |
| mid | 22% | 1.04% | 0.30 | 0.18 |
| high | 52% | 2.49% | 0.86 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOME@2016-08-04 | HOME | -0.633% | -13.2% | 172 |
| GES@2004-01-02 | GES | 0.318% | 6.6% | 857 |
| PLAY@2014-10-10 | PLAY | -0.312% | -6.5% | 535 |
| DSW@2005-06-29 | DBI | -0.271% | -5.7% | 24 |
| CIEN@2004-01-02 | CIEN | 0.267% | 5.6% | 1021 |
| BWS@2004-01-02 | CAL | 0.255% | 5.3% | 806 |
| GEF@2004-01-02 | GEF | -0.249% | -5.2% | 1016 |
| LE@2014-04-07 | LE | 0.226% | 4.7% | 276 |
| BBBY@2004-01-02 | BBBY | 0.216% | 4.5% | 362 |
| PVH@2004-01-02 | PVH | 0.207% | 4.3% | 907 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.04287 | -57.2% | -2.4508% | -5.1% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.03112 | 62.1% | 1.9327% | 4.0% |  |
| 2020-03-17 | TERP@2014-07-18 | TERP | -0.06211 | 26.3% | -1.6341% | -3.4% |  |
| 2020-03-16 | PLAY@2014-10-10 | PLAY | 0.03367 | -45.7% | -1.5402% | -3.2% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | 0.03473 | -40.8% | -1.4170% | -3.0% |  |
| 2018-09-07 | KFY@2004-01-02 | KFY | 0.05880 | -23.4% | -1.3788% | -2.9% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | 0.02356 | -54.4% | -1.2820% | -2.7% |  |
| 2015-12-09 | VRA@2010-10-21 | VRA | -0.02741 | 46.1% | -1.2636% | -2.6% |  |
| 2018-09-07 | OKTA@2017-04-07 | OKTA | 0.06192 | 19.5% | 1.2055% | 2.5% |  |
| 2020-03-13 | CTRN@2005-05-18 | CTRN | 0.04056 | 29.3% | 1.1894% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.42 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **90,407**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
