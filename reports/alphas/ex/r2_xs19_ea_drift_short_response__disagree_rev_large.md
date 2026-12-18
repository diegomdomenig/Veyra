# r2_xs19_ea_drift_short_response__disagree_rev_large

As __disagree_rev, large half only.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.87 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.91 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 19% / 38% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 3.66 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0075 / 3.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.69 |
| Sharpe, net, traded one session later | 0.68 |
| Sharpe, net of the cost model ($100M) | 0.66 |
| annual return, net of 5 bps | 1.86% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.18% / 0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.70 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.62 | 0.56 |
| residual Sharpe after momentum and reversal | 0.87 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.69 |
| rank IC x 100 | 0.17 | 0.17 |
| IC t-stat | 3.66 | 3.49 |
| P&L t-stat, gross, unsmoothed | 2.03 | 1.77 |
| Sharpe, gross, best-net half-life | 0.91 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 | 0.54 |
| best-net half-life | 60 | 40 |
| style R² | 0.58 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.92 | **0.87** | 0.38 | 0.01 | 0.39 |
| unsmoothed (h0) | 0.62 | 0.52 | 0.37 | -0.02 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | 0.24 | 0.05 | -0.07 | 0.09 | 0.58 | -0.01 | 0.50 | -0.01 | -0.41 | -0.40 | -0.33 | -0.35 | 0.44 | 0.58 | 0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.62 | -1.17% | 3.37% | 26.8% |
| 2 | 0.15 | 0.75 | 0.54% | 2.00% | 15.9% |
| 5 | 0.23 | 0.67 | 0.75% | 1.18% | 9.4% |
| 10 | 0.41 | 0.75 | 1.21% | 0.77% | 6.1% |
| 20 | 0.59 | 0.87 | 1.68% | 0.54% | 4.3% |
| 40 | 0.69 | 0.92 | 1.87% | 0.40% | 3.2% |
| 60 | 0.69 | 0.91 | 1.86% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.17 | 0.18 | 0.19 | 0.20 | 0.18 | 0.15 | 0.17 | 0.10 | 0.09 | 0.07 | 0.04 | 0.05 | 0.07 | 0.06 | 0.08 | 0.06 | 0.06 | 0.08 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.60 | 0.30 | 0.12 | -0.97 | 0.65 | 0.37 |
| 2013 | -0.16 | -1.93 | -2.31 | -2.48 | -3.85 | -1.99 | -2.34 |
| 2014 | 0.11 | 1.37 | 1.04 | 1.26 | 0.03 | 1.29 | 0.97 |
| 2015 | 0.28 | 1.34 | 1.09 | 0.25 | -0.72 | 1.38 | 1.14 |
| 2016 | 0.07 | -1.43 | -1.67 | -0.85 | -1.94 | -1.41 | -1.64 |
| 2017 | 0.56 | 2.66 | 2.35 | 2.80 | 1.68 | 2.43 | 2.15 |
| 2018 | 0.19 | 2.70 | 2.42 | 1.08 | -0.06 | 2.77 | 2.52 |
| 2019 | 0.19 | -0.05 | -0.28 | 0.76 | -0.03 | -0.11 | -0.33 |
| 2020 | 0.31 | 1.84 | 1.67 | 2.01 | 1.44 | 1.91 | 1.75 |
| 2021 | 0.02 | 1.47 | 1.27 | 0.11 | -0.65 | 1.39 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.92

- Top 1% of name-days: 38% of the gross P&L (19% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 2.46% against 2.52%).
- Against the market: long side 2.20% a year (Sharpe 0.65), short side 0.33% (Sharpe 0.15; positive = its names lagged the market); long share 87%. Raw: long 10.06%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.04% | 0.14 | 0.03 |
| mid | 30% | 0.76% | 0.70 | 0.31 |
| high | 68% | 1.73% | 0.76 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FTNT@2009-11-18 | FTNT | 0.211% | 8.3% | 2371 |
| IMMU@2004-01-02 |  | 0.128% | 5.1% | 548 |
| VEEV@2013-10-16 | VEEV | 0.121% | 4.8% | 1658 |
| HUBS@2014-10-09 | HUBS | 0.110% | 4.4% | 857 |
| ADSK@2004-01-02 | ADSK | -0.109% | -4.3% | 2517 |
| SQ@2015-11-19 | SQ | 0.108% | 4.3% | 1108 |
| WDAY@2012-10-12 | WDAY | 0.105% | 4.2% | 2035 |
| CRM@2004-06-23 | CRM | 0.095% | 3.8% | 2517 |
| EPAM@2012-02-08 | EPAM | 0.095% | 3.8% | 1422 |
| SPLK@2012-04-19 | SPLK | 0.095% | 3.8% | 2160 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.01058 | 98.0% | 1.0366% | 4.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00633 | 64.9% | 0.4105% | 1.6% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00785 | -42.9% | -0.3366% | -1.3% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.00814 | 38.8% | 0.3157% | 1.3% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | 0.00595 | 46.6% | 0.2775% | 1.1% |  |
| 2012-07-09 | AGP@2004-01-02 | AGP | 0.00708 | 38.0% | 0.2691% | 1.1% |  |
| 2012-12-20 | NYX@2006-03-08 | NYX | -0.00787 | 34.1% | -0.2683% | -1.1% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00481 | 54.5% | -0.2618% | -1.0% |  |
| 2013-04-08 | LUFK@2004-01-02 | LUFK | 0.00687 | 37.6% | 0.2583% | 1.0% |  |
| 2020-03-26 | ESNT@2013-10-31 | ESNT | 0.00955 | 26.1% | 0.2488% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.62

- Top 1% of name-days: 15% of the gross P&L (21% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 2.38% against 2.44%).
- Against the market: long side 1.26% a year (Sharpe 0.28), short side 1.18% (Sharpe 0.34; positive = its names lagged the market); long share 52%. Raw: long 8.59%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.21% | -0.39 | 0.02 |
| mid | 44% | 1.08% | 0.56 | 0.27 |
| high | 64% | 1.57% | 0.46 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WDAY@2012-10-12 | WDAY | 0.455% | 18.7% | 607 |
| MU@2004-01-02 | MU | -0.307% | -12.6% | 454 |
| IMMU@2004-01-02 | IMMU | 0.269% | 11.0% | 150 |
| BF.B@2004-01-02 | BF.B | 0.225% | 9.2% | 489 |
| MDLA@2019-07-19 | MDLA | 0.220% | 9.0% | 60 |
| HELE@2004-01-02 | HELE | 0.190% | 7.8% | 229 |
| STZ@2004-01-02 | STZ | -0.178% | -7.3% | 435 |
| COUP@2016-10-06 | COUP | 0.174% | 7.1% | 247 |
| CFG@2014-09-24 | CFG | 0.173% | 7.1% | 357 |
| SFIX@2017-11-17 | SFIX | -0.172% | -7.1% | 59 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.02201 | 98.0% | 2.1571% | 8.9% |  |
| 2019-04-17 | HQY@2014-07-31 | HQY | 0.13296 | -11.7% | -1.5535% | -6.4% |  |
| 2019-10-16 | WDAY@2012-10-12 | WDAY | -0.13427 | -11.3% | 1.5211% | 6.2% |  |
| 2017-01-11 | WDAY@2012-10-12 | WDAY | 0.14709 | 9.9% | 1.4541% | 6.0% |  |
| 2015-10-22 | LLTC@2004-01-02 | LLTC | -0.23782 | 5.8% | -1.3864% | -5.7% |  |
| 2015-04-27 | AKN@2004-11-24 | AKRX | 0.05119 | -22.0% | -1.1250% | -4.6% |  |
| 2020-12-29 | TWST@2018-10-31 | TWST | 0.07528 | -13.3% | -0.9977% | -4.1% |  |
| 2012-07-06 | RHAT@2004-01-02 | RHT | 0.14186 | -6.6% | -0.9337% | -3.8% |  |
| 2020-10-22 | CFG@2014-09-24 | CFG | 0.18325 | 4.8% | 0.8713% | 3.6% |  |
| 2016-06-27 | BOX@2015-01-23 | BOX | 0.08462 | -9.8% | -0.8302% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.19 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **35,926**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
