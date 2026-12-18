# r2_in27_stake_depletion__tail30_s

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -max(DEP - 0.3, 0) among firms where a counted owner sold (DEP > 0; gated: the no-selling firms left out); W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.08** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.27 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.20 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 324% / 16% / 305% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 3.31 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.23 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / -0.68% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.08 | 0.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.08 | 0.07 |
| residual Sharpe after momentum and reversal | 0.27 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | -0.20 | -0.03 |
| rank IC x 100 | 0.38 | 0.32 |
| IC t-stat | 3.31 | 3.36 |
| P&L t-stat, gross, unsmoothed | -0.23 | 0.21 |
| Sharpe, gross, best-net half-life | -0.09 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.18 |
| best-net half-life | 20 | 20 |
| style R² | 0.52 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.08 | **0.27** | -0.27 | -0.03 | 0.40 |
| unsmoothed (h0) | -0.08 | 0.27 | -0.27 | -0.03 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.07 | -0.25 | -0.05 | 0.09 | -0.14 | -0.59 | 0.05 | -0.46 | 0.00 | 0.38 | 0.36 | 0.31 | 0.33 | -0.36 | 0.52 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | -0.08 | -0.81% | 0.41% | 3.3% |
| 2 | -0.40 | -0.10 | -0.78% | 0.34% | 2.7% |
| 5 | -0.39 | -0.10 | -0.75% | 0.31% | 2.5% |
| 10 | -0.38 | -0.10 | -0.73% | 0.29% | 2.3% |
| 20 | -0.37 | -0.09 | -0.71% | 0.27% | 2.2% |
| 40 | -0.38 | -0.11 | -0.72% | 0.26% | 2.1% |
| 60 | -0.40 | -0.13 | -0.75% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.37 | 0.37 | 0.38 | 0.39 | 0.39 | 0.39 | 0.39 | 0.39 | 0.38 | 0.39 | 0.40 | 0.41 | 0.41 | 0.41 | 0.42 | 0.42 | 0.43 | 0.43 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 1.74 | 1.24 | 1.74 | 1.24 | 1.34 | 0.95 |
| 2013 | 0.51 | -0.33 | -0.96 | -0.33 | -0.96 | -0.07 | -0.57 |
| 2014 | 0.39 | -0.91 | -1.44 | -0.91 | -1.44 | -1.17 | -1.58 |
| 2015 | 0.59 | -0.18 | -0.56 | -0.18 | -0.56 | 0.19 | -0.11 |
| 2016 | -0.01 | 1.67 | 1.27 | 1.67 | 1.27 | 2.13 | 1.84 |
| 2017 | 0.56 | -0.43 | -0.95 | -0.43 | -0.95 | -0.37 | -0.77 |
| 2018 | 0.48 | -0.94 | -1.30 | -0.94 | -1.30 | -1.09 | -1.37 |
| 2019 | 0.42 | 0.11 | -0.18 | 0.11 | -0.18 | 0.04 | -0.20 |
| 2020 | 0.68 | -1.76 | -2.02 | -1.76 | -2.02 | -1.98 | -2.19 |
| 2021 | -0.24 | 0.95 | 0.69 | 0.95 | 0.69 | 0.84 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.08

- Top 1% of name-days: 324% of the gross P&L (16% of the absolute contributions); top 10 names: 305%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -0.37% against -0.15%).
- Against the market: long side 0.44% a year (Sharpe 0.26), short side -0.61% (Sharpe -0.20; positive = its names lagged the market); long share -259%. Raw: long 8.32%, short -8.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -322% | 0.48% | 0.52 | 0.24 |
| mid | 300% | -0.45% | -0.44 | 0.33 |
| high | 121% | -0.18% | -0.16 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.096% | -64.6% | 2033 |
| TTD@2016-09-21 | TTD | -0.089% | 59.6% | 1070 |
| BOOT@2014-10-30 | BOOT | -0.066% | 44.4% | 1085 |
| CDLX@2018-02-09 | CDLX | -0.063% | 42.0% | 588 |
| GPAC@2015-10-29 | PRPL | -0.059% | 39.5% | 442 |
| ROKU@2017-09-28 | ROKU | -0.058% | 38.9% | 819 |
| MHO@2004-01-02 | MHO | -0.056% | 37.3% | 2414 |
| COUP@2016-10-06 | COUP | -0.054% | 36.3% | 1070 |
| NOW@2012-06-29 | NOW | -0.054% | 36.0% | 2142 |
| WING@2015-06-12 | WING | -0.053% | 35.9% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00295 | -86.4% | 0.2551% | -17.1% | yes |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | -0.00339 | -71.8% | 0.2435% | -16.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00276 | -84.5% | 0.2330% | -15.7% | yes |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00271 | 79.9% | -0.2163% | 14.5% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00258 | -82.8% | 0.2136% | -14.4% | yes |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00240 | -87.3% | 0.2093% | -14.1% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00199 | 103.9% | 0.2069% | -13.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00152 | 134.8% | 0.2054% | -13.8% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00292 | 67.6% | -0.1972% | 13.3% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00265 | 69.2% | -0.1832% | 12.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.30 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **65,116**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
