# r2_in27_stake_depletion__tail30

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -max(DEP - 0.3, 0): heavy depletion only, every name below 30% tied at 0, carried; W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.14** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.20 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.26 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 165% / 17% / 164% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.41 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 86% |
| event IC (scored names only), mean / t-stat | 0.0032 / 1.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.43 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / -0.68% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.14 | 0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.14 | 0.04 |
| residual Sharpe after momentum and reversal | 0.20 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | -0.26 | -0.06 |
| rank IC x 100 | 0.21 | 0.09 |
| IC t-stat | 1.41 | 0.72 |
| P&L t-stat, gross, unsmoothed | -0.43 | 0.12 |
| Sharpe, gross, best-net half-life | -0.15 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.19 |
| best-net half-life | 20 | 20 |
| style R² | 0.55 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.14 | **0.20** | -0.29 | -0.04 | 0.43 |
| unsmoothed (h0) | -0.14 | 0.20 | -0.29 | -0.04 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.08 | -0.24 | -0.06 | 0.08 | -0.12 | -0.59 | 0.06 | -0.49 | -0.00 | 0.40 | 0.38 | 0.32 | 0.35 | -0.37 | 0.55 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | -0.14 | -0.95% | 0.41% | 3.2% |
| 2 | -0.45 | -0.17 | -0.92% | 0.33% | 2.6% |
| 5 | -0.44 | -0.16 | -0.89% | 0.31% | 2.4% |
| 10 | -0.42 | -0.16 | -0.86% | 0.29% | 2.3% |
| 20 | -0.41 | -0.15 | -0.82% | 0.27% | 2.2% |
| 40 | -0.41 | -0.16 | -0.82% | 0.26% | 2.1% |
| 60 | -0.43 | -0.17 | -0.85% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.20 | 0.20 | 0.21 | 0.22 | 0.22 | 0.21 | 0.21 | 0.22 | 0.21 | 0.20 | 0.22 | 0.22 | 0.22 | 0.23 | 0.23 | 0.23 | 0.24 | 0.24 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.57 | 1.10 | 1.57 | 1.10 | 1.20 | 0.83 |
| 2013 | 0.23 | -0.11 | -0.73 | -0.11 | -0.73 | 0.14 | -0.36 |
| 2014 | 0.17 | -0.98 | -1.50 | -0.98 | -1.50 | -1.20 | -1.60 |
| 2015 | 0.19 | -0.51 | -0.88 | -0.51 | -0.88 | -0.17 | -0.46 |
| 2016 | -0.22 | 1.76 | 1.38 | 1.76 | 1.38 | 2.19 | 1.91 |
| 2017 | 0.57 | -0.67 | -1.16 | -0.67 | -1.16 | -0.54 | -0.93 |
| 2018 | 0.43 | -0.93 | -1.26 | -0.93 | -1.26 | -1.10 | -1.37 |
| 2019 | 0.58 | 0.27 | -0.01 | 0.27 | -0.01 | 0.24 | 0.01 |
| 2020 | 0.79 | -1.83 | -2.07 | -1.83 | -2.07 | -2.05 | -2.25 |
| 2021 | -0.90 | 0.74 | 0.49 | 0.74 | 0.49 | 0.65 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.14

- Top 1% of name-days: 165% of the gross P&L (17% of the absolute contributions); top 10 names: 164%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -0.52% against -0.29%).
- Against the market: long side 0.31% a year (Sharpe 0.20), short side -0.61% (Sharpe -0.21; positive = its names lagged the market); long share -100%. Raw: long 8.18%, short -8.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -150% | 0.44% | 0.47 | 0.24 |
| mid | 171% | -0.50% | -0.48 | 0.33 |
| high | 80% | -0.23% | -0.20 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TTD@2016-09-21 | TTD | -0.087% | 29.7% | 1070 |
| BOOT@2014-10-30 | BOOT | -0.066% | 22.6% | 1471 |
| GME@2004-01-02 | GME | 0.064% | -22.0% | 2285 |
| CDLX@2018-02-09 | CDLX | -0.061% | 20.9% | 588 |
| GPAC@2015-10-29 | PRPL | -0.057% | 19.6% | 442 |
| ROKU@2017-09-28 | ROKU | -0.057% | 19.3% | 819 |
| WING@2015-06-12 | WING | -0.054% | 18.5% | 1407 |
| MHO@2004-01-02 | MHO | -0.054% | 18.5% | 2517 |
| NOW@2012-06-29 | NOW | -0.053% | 18.3% | 2142 |
| COUP@2016-10-06 | COUP | -0.053% | 18.1% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00290 | -86.4% | 0.2508% | -8.6% | yes |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | -0.00333 | -71.8% | 0.2390% | -8.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00274 | -84.5% | 0.2317% | -7.9% | yes |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00274 | 79.9% | -0.2192% | 7.5% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00258 | -82.8% | 0.2140% | -7.3% | yes |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00234 | -87.3% | 0.2039% | -7.0% | yes |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00293 | 67.6% | -0.1983% | 6.8% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00261 | 69.2% | -0.1807% | 6.2% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.00303 | 59.0% | -0.1786% | 6.1% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00307 | 57.2% | -0.1759% | 6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.13 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **65,046**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
