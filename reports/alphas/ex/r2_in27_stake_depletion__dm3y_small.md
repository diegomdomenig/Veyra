# r2_in27_stake_depletion__dm3y_small

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -(DEP - its own mean over the trailing 3 years, sampled every 21 sessions at lags 0 .. 693, at least 24 samples), W = 252 sessions; the less liquid half of the universe only (63-session dollar volume through t-1).

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.36 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 163% / 14% / 11% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.55 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / -0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.56 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.41 | 0.52 |
| residual Sharpe after momentum and reversal | 0.75 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.46 |
| rank IC x 100 | -0.03 | -0.06 |
| IC t-stat | -0.55 | -1.02 |
| P&L t-stat, gross, unsmoothed | 1.35 | 1.63 |
| Sharpe, gross, best-net half-life | 0.46 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.28 |
| best-net half-life | 20 | 20 |
| style R² | 0.25 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.46 | **0.75** | -0.19 | -0.01 | 0.23 |
| unsmoothed (h0) | 0.41 | 0.75 | -0.21 | -0.02 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | 0.01 | -0.12 | 0.02 | 0.02 | 0.01 | -0.48 | 0.01 | -0.27 | -0.02 | 0.17 | 0.19 | 0.11 | 0.18 | -0.14 | 0.25 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.41 | -0.07% | 0.57% | 4.6% |
| 2 | 0.07 | 0.43 | 0.12% | 0.42% | 3.3% |
| 5 | 0.10 | 0.44 | 0.18% | 0.37% | 2.9% |
| 10 | 0.12 | 0.45 | 0.22% | 0.34% | 2.7% |
| 20 | 0.14 | 0.46 | 0.25% | 0.32% | 2.5% |
| 40 | 0.13 | 0.44 | 0.23% | 0.30% | 2.4% |
| 60 | 0.10 | 0.41 | 0.18% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.04 | -0.04 | -0.05 | -0.05 | -0.04 | -0.04 | -0.03 | -0.04 | -0.04 | -0.04 | -0.04 | -0.05 | -0.04 | -0.05 | -0.05 | -0.05 | -0.04 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | -0.05 | -0.43 | 0.26 | -0.30 | -0.05 | -0.43 |
| 2013 | -0.12 | -1.91 | -2.32 | -1.53 | -2.13 | -1.91 | -2.32 |
| 2014 | 0.04 | 0.36 | -0.02 | 0.12 | -0.46 | 0.36 | -0.02 |
| 2015 | -0.27 | 0.12 | -0.15 | -0.03 | -0.42 | 0.12 | -0.15 |
| 2016 | 0.32 | 2.67 | 2.36 | 2.77 | 2.31 | 2.67 | 2.36 |
| 2017 | -0.18 | -0.78 | -1.11 | -0.53 | -1.03 | -0.78 | -1.11 |
| 2018 | -0.09 | 0.12 | -0.19 | -0.10 | -0.53 | 0.12 | -0.19 |
| 2019 | 0.19 | 0.88 | 0.58 | 1.47 | 1.02 | 0.88 | 0.58 |
| 2020 | 0.00 | 1.26 | 0.97 | 0.59 | 0.23 | 1.26 | 0.97 |
| 2021 | -0.08 | 0.70 | 0.39 | 0.49 | 0.06 | 0.70 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.46

- Top 1% of name-days: 163% of the gross P&L (14% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.61% against 0.82%).
- Against the market: long side 1.03% a year (Sharpe 0.50), short side -0.20% (Sharpe -0.10; positive = its names lagged the market); long share 125%. Raw: long 8.89%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.46% | 0.33 | 0.65 |
| mid | 43% | 0.36% | 0.33 | 0.35 |
| high | -0% | -0.00% | -0.03 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.059% | 7.3% | 1498 |
| EHTH@2006-10-13 | EHTH | -0.056% | -6.9% | 1823 |
| TPIC@2016-07-22 | TPIC | 0.056% | 6.8% | 774 |
| GPAC@2015-10-29 | PRPL | -0.055% | -6.7% | 441 |
| EVH@2015-06-05 | EVH | 0.053% | 6.5% | 1172 |
| OYOG@2004-01-02 | GEOS | -0.052% | -6.4% | 1298 |
| LOPE@2008-11-20 | LOPE | -0.052% | -6.3% | 2517 |
| AERI@2013-10-25 | AERI | 0.047% | 5.8% | 1576 |
| ENTA@2013-03-21 | ENTA | 0.044% | 5.4% | 1729 |
| UNFI@2004-01-02 | UNFI | 0.044% | 5.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00234 | 168.1% | -0.3930% | -4.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00285 | 120.1% | 0.3425% | 4.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00197 | 145.0% | 0.2861% | 3.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00189 | 146.0% | -0.2758% | -3.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00286 | -87.3% | 0.2499% | 3.1% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 230.9% | 0.2373% | 2.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00261 | 87.7% | -0.2293% | -2.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00187 | 119.6% | -0.2242% | -2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00129 | 170.8% | 0.2210% | 2.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00170 | 130.0% | 0.2210% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: 95% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.53% against 0.75%).
- Against the market: long side 0.90% a year (Sharpe 0.43), short side -0.16% (Sharpe -0.08; positive = its names lagged the market); long share 121%. Raw: long 8.78%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 0.59% | 0.42 | 0.65 |
| mid | 21% | 0.16% | 0.14 | 0.35 |
| high | 0% | 0.00% | 0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPAC@2015-10-29 | PRPL | -0.058% | -7.7% | 378 |
| EHTH@2006-10-13 | EHTH | -0.055% | -7.3% | 1287 |
| LOPE@2008-11-20 | LOPE | -0.054% | -7.1% | 1982 |
| PTCT@2013-06-20 | PTCT | 0.053% | 7.1% | 1066 |
| MYGN@2004-01-02 | MYGN | 0.052% | 6.9% | 1265 |
| OYOG@2004-01-02 | GEOS | -0.052% | -6.9% | 1298 |
| MGNX@2013-10-10 | MGNX | 0.048% | 6.4% | 1495 |
| PTLA@2013-05-22 | PTLA | 0.047% | 6.2% | 544 |
| ASTM@2004-01-02 | VCEL | 0.045% | 6.0% | 457 |
| FPRX@2013-09-18 | FPRX | -0.045% | -6.0% | 1007 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00292 | 120.1% | 0.3506% | 4.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00207 | 168.1% | -0.3472% | -4.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00230 | 145.0% | 0.3332% | 4.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00197 | 146.0% | -0.2874% | -3.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00192 | 130.0% | 0.2492% | 3.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00106 | 230.9% | 0.2457% | 3.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00178 | 130.4% | 0.2321% | 3.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00193 | 119.6% | -0.2306% | -3.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00229 | 96.0% | 0.2196% | 2.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00240 | 87.7% | -0.2102% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.16 | 1.93 |

## Trials

Trials in this window, every evaluation counted: **65,522**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
