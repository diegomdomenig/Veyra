# r2_xs19_ea_drift_short_response__disagree_rev_small

As __disagree_rev, small half only.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.62 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.92 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 25% / -16% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 3.70 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0062 / 2.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.72 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 2.01% |
| daily turnover | 4.8% |
| cost-model cost a year | 2.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.24% / 0.59% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.73 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.58 | 0.65 |
| residual Sharpe after momentum and reversal | 0.62 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.82 |
| rank IC x 100 | 0.19 | 0.18 |
| IC t-stat | 3.70 | 3.28 |
| P&L t-stat, gross, unsmoothed | 1.72 | 1.96 |
| Sharpe, gross, best-net half-life | 0.74 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.51 |
| best-net half-life | 20 | 10 |
| style R² | 0.43 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.77 | **0.62** | 0.45 | 0.07 | 0.25 |
| unsmoothed (h0) | 0.58 | 0.46 | 0.38 | 0.05 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.07 | 0.22 | -0.00 | 0.00 | 0.10 | 0.47 | -0.10 | 0.38 | -0.01 | -0.33 | -0.30 | -0.24 | -0.25 | 0.47 | 0.43 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.58 | -0.31% | 3.34% | 26.5% |
| 2 | -0.07 | 0.31 | -0.43% | 2.04% | 16.2% |
| 5 | 0.31 | 0.62 | 1.50% | 1.26% | 10.0% |
| 10 | 0.51 | 0.77 | 2.07% | 0.84% | 6.7% |
| 20 | 0.52 | 0.74 | 2.01% | 0.60% | 4.8% |
| 40 | 0.49 | 0.68 | 1.84% | 0.47% | 3.8% |
| 60 | 0.51 | 0.69 | 1.92% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.22 | 0.24 | 0.24 | 0.23 | 0.22 | 0.20 | 0.19 | 0.17 | 0.17 | 0.14 | 0.11 | 0.11 | 0.11 | 0.11 | 0.10 | 0.16 | 0.17 | 0.17 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.35 | 0.04 | -0.22 | -0.95 | 0.55 | 0.28 |
| 2013 | -0.01 | -0.70 | -1.15 | -0.90 | -1.79 | -0.20 | -0.58 |
| 2014 | 0.15 | 2.77 | 2.34 | 1.24 | 0.36 | 2.67 | 2.34 |
| 2015 | 0.31 | 1.48 | 1.16 | 1.66 | 0.90 | 0.90 | 0.64 |
| 2016 | 0.12 | -0.75 | -1.03 | -1.34 | -2.04 | -1.02 | -1.24 |
| 2017 | 0.26 | 3.86 | 3.54 | 2.94 | 2.20 | 3.59 | 3.34 |
| 2018 | 0.15 | 1.61 | 1.20 | 0.13 | -0.64 | 1.46 | 1.16 |
| 2019 | 0.42 | 0.11 | -0.22 | 1.35 | 0.78 | -0.29 | -0.56 |
| 2020 | 0.24 | 1.24 | 1.07 | 1.67 | 1.26 | 1.25 | 1.11 |
| 2021 | 0.23 | -0.65 | -0.82 | -0.81 | -1.28 | -0.44 | -0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.77

- Top 1% of name-days: 24% of the gross P&L (25% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 3.56% against 3.16%).
- Against the market: long side 2.37% a year (Sharpe 0.69), short side 0.77% (Sharpe 0.23; positive = its names lagged the market); long share 76%. Raw: long 10.19%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 1.57% | 0.63 | 0.58 |
| mid | 80% | 2.51% | 0.97 | 0.38 |
| high | -29% | -0.92% | -0.55 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.622% | -19.7% | 850 |
| NMBL@2013-12-13 |  | -0.145% | -4.6% | 483 |
| AVN@2004-01-02 |  | 0.136% | 4.3% | 120 |
| BOX@2015-01-23 | BOX | 0.129% | 4.1% | 1276 |
| FRAN@2011-07-22 | FRAN | -0.122% | -3.9% | 1264 |
| SKUL@2011-07-20 | SKUL | -0.120% | -3.8% | 813 |
| DOMO@2018-06-29 | DOMO | 0.118% | 3.7% | 582 |
| RDUS@2014-06-06 | RDUS | 0.118% | 3.7% | 463 |
| ISIS@2004-01-02 | IONS | -0.118% | -3.7% | 1821 |
| QSFT@2004-01-02 |  | 0.116% | 3.7% | 173 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.01876 | 134.8% | -2.5290% | -8.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01876 | 92.7% | -1.7389% | -5.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01870 | 67.9% | -1.2692% | -4.0% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.01883 | -60.0% | 1.1296% | 3.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.01282 | 85.3% | 1.0937% | 3.5% |  |
| 2012-03-09 | QSFT@2004-01-02 | QSFT | 0.04006 | 24.1% | 0.9643% | 3.1% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.01871 | 51.1% | -0.9555% | -3.0% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.01557 | 57.4% | -0.8937% | -2.8% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.01878 | -44.3% | 0.8316% | 2.6% |  |
| 2021-02-04 | GME@2004-01-02 | GME | -0.01810 | -42.1% | 0.7621% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: 8% of the gross P&L (21% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 3.29% against 3.27%).
- Against the market: long side 2.45% a year (Sharpe 0.53), short side 0.83% (Sharpe 0.18; positive = its names lagged the market); long share 75%. Raw: long 9.36%, short -6.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.96% | 0.49 | 0.55 |
| mid | 62% | 2.02% | 0.54 | 0.36 |
| high | -21% | -0.70% | -0.29 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.964% | -29.5% | 236 |
| HOME@2016-08-04 | HOME | 0.588% | 18.0% | 128 |
| CMTL@2004-01-02 | CMTL | -0.281% | -8.6% | 603 |
| NMBL@2013-12-13 | NMBL | -0.279% | -8.5% | 171 |
| PRGS@2004-01-02 | PRGS | 0.260% | 7.9% | 567 |
| KMRT@2004-01-02 | SHLD | 0.254% | 7.8% | 192 |
| RECN@2004-01-02 | RGP | -0.231% | -7.1% | 429 |
| DOMO@2018-06-29 | DOMO | 0.216% | 6.6% | 172 |
| DBRN@2004-01-02 | ASNA | 0.212% | 6.5% | 146 |
| BBBY@2004-01-02 | BBBY | 0.208% | 6.4% | 67 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-13 | GME@2004-01-02 | GME | -0.07746 | 57.4% | -4.4454% | -13.6% |  |
| 2021-01-14 | GME@2004-01-02 | GME | -0.08275 | 27.1% | -2.2427% | -6.9% |  |
| 2012-10-08 | PRGS@2004-01-02 | PRGS | -0.16232 | -13.8% | 2.2368% | 6.8% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.08099 | 24.8% | -2.0095% | -6.1% |  |
| 2016-10-19 | CONN@2004-01-02 | CONN | -0.12598 | 14.4% | -1.8098% | -5.5% |  |
| 2017-07-20 | SHLM@2004-01-02 | SHLM | -0.10514 | -16.7% | 1.7580% | 5.4% |  |
| 2019-01-17 | SIG@2004-11-16 | SIG | -0.06374 | -24.7% | 1.5724% | 4.8% |  |
| 2018-10-12 | SGH@2017-05-24 | SGH | 0.18398 | 8.2% | 1.5022% | 4.6% |  |
| 2018-10-19 | SGH@2017-05-24 | SGH | 0.27840 | -4.6% | -1.2945% | -4.0% |  |
| 2020-04-28 | AIR@2004-01-02 | AIR | -0.10860 | 11.6% | -1.2583% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.24 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **35,940**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
