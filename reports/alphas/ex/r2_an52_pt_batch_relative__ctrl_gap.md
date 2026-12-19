# r2_an52_pt_batch_relative__ctrl_gap

Control: the batch-relative price move since each broker's previous target (gapP in place of dT, route (c) items): is the relative raise relative momentum?.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.01 / -0.54 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.18 / -0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6% / 30% / -59% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 0.97 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / 0.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 48% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.51 | -0.27 |
| residual Sharpe after momentum and reversal | 0.01 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.24 |
| rank IC x 100 | 0.06 | 0.06 |
| IC t-stat | 0.97 | 0.72 |
| P&L t-stat, gross, unsmoothed | -1.27 | -0.77 |
| Sharpe, gross, best-net half-life | 0.15 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **0.01** | 0.32 | -0.00 | 0.14 |
| unsmoothed (h0) | -0.51 | -0.54 | 0.21 | -0.11 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | 0.06 | 0.01 | -0.04 | -0.02 | 0.35 | -0.01 | 0.16 | 0.10 | -0.17 | -0.14 | -0.15 | -0.11 | 0.13 | 0.15 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | -0.51 | -2.87% | 0.86% | 6.8% |
| 2 | -0.50 | -0.30 | -1.94% | 0.65% | 5.2% |
| 5 | -0.33 | -0.16 | -1.30% | 0.56% | 4.4% |
| 10 | -0.30 | -0.14 | -1.14% | 0.46% | 3.6% |
| 20 | -0.19 | -0.05 | -0.69% | 0.38% | 3.0% |
| 40 | 0.00 | 0.13 | 0.01% | 0.34% | 2.7% |
| 60 | 0.02 | 0.15 | 0.06% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.13 | 0.14 | 0.13 | 0.13 | 0.12 | 0.10 | 0.10 | 0.09 | 0.07 | 0.11 | 0.10 | 0.11 | 0.13 | 0.11 | 0.06 | 0.09 | 0.07 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.40 | 0.32 | -0.20 | -0.36 | 0.40 | 0.32 |
| 2013 | -0.14 | 1.56 | 1.31 | -0.95 | -1.44 | 1.56 | 1.31 |
| 2014 | -0.28 | -0.32 | -0.44 | -1.64 | -1.77 | -0.32 | -0.44 |
| 2015 | -0.93 | 0.46 | 0.35 | -1.73 | -1.77 | 0.46 | 0.35 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.20 | -0.63 | -0.80 | -0.68 | -0.97 | -0.63 | -0.80 |
| 2019 | 0.18 | -0.11 | -0.28 | 1.19 | 0.82 | -0.11 | -0.28 |
| 2020 | 0.27 | -0.03 | -0.22 | -0.41 | -0.85 | -0.03 | -0.22 |
| 2021 | 0.25 | 0.35 | 0.11 | -0.30 | -0.87 | 0.35 | 0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: -6% of the gross P&L (30% of the absolute contributions); top 10 names: -59%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.70% against 0.57%).
- Against the market: long side 0.05% a year (Sharpe 0.01), short side 0.51% (Sharpe 0.09; positive = its names lagged the market); long share 10%. Raw: long 6.27%, short -5.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 121% | 0.69% | 0.36 | 0.05 |
| mid | -83% | -0.47% | -0.17 | 0.18 |
| high | 62% | 0.35% | 0.14 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGEN@2004-01-02 | SGEN | -0.650% | -114.7% | 627 |
| SYRG@2011-07-27 | SYRG | 0.359% | 63.3% | 192 |
| BBG@2004-12-10 | BBG | 0.358% | 63.1% | 192 |
| BCEI@2011-12-15 |  | -0.324% | -57.2% | 833 |
| PYPL@2015-07-20 | PYPL | -0.301% | -53.0% | 926 |
| NOG@2008-03-26 | NOG | -0.255% | -45.0% | 192 |
| AKN@2004-11-24 | AKRX | 0.238% | 41.9% | 134 |
| CWEI@2004-01-02 | CWEI | 0.226% | 39.8% | 192 |
| TWTR@2013-11-07 | TWTR | 0.221% | 39.0% | 926 |
| REXX@2007-07-25 | REXX | -0.208% | -36.6% | 312 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-11-28 | BBG@2004-12-10 | BBG | -0.09460 | -24.1% | 2.2764% | 40.2% |  |
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.12277 | -18.5% | -2.2739% | -40.2% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | 0.14850 | 14.7% | 2.1833% | 38.6% |  |
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.14123 | 14.8% | 2.0847% | 36.8% |  |
| 2014-11-28 | CWEI@2004-01-02 | CWEI | -0.07550 | -25.6% | 1.9309% | 34.1% |  |
| 2014-12-17 | BBG@2004-12-10 | BBG | -0.09983 | 19.1% | -1.9081% | -33.7% |  |
| 2014-12-16 | SYRG@2011-07-27 | SYRG | 0.16018 | 11.8% | 1.8908% | 33.4% |  |
| 2014-10-27 | SYRG@2011-07-27 | SYRG | 0.14204 | -11.6% | -1.6449% | -29.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01396 | 112.4% | -1.5687% | -27.7% |  |
| 2014-12-19 | SYRG@2011-07-27 | SYRG | 0.16712 | 8.5% | 1.4261% | 25.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.51

- Top 1% of name-days: 96% of the gross P&L (22% of the absolute contributions); top 10 names: 91%.
- Returns clipped at ±30%: gross Sharpe -0.49 (return a year -1.82% against -1.89%).
- Against the market: long side -1.95% a year (Sharpe -0.37), short side 0.06% (Sharpe 0.01; positive = its names lagged the market); long share 103%. Raw: long 3.40%, short -5.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | 0.03% | 0.01 | 0.04 |
| mid | 87% | -1.64% | -0.61 | 0.11 |
| high | 14% | -0.27% | -0.11 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 |  | -0.827% | 43.9% | 396 |
| PVA@2004-01-02 | PVA | -0.715% | 37.9% | 18 |
| OAS@2010-06-17 | OAS | -0.486% | 25.8% | 125 |
| BBG@2004-12-10 | BBG | 0.431% | -22.8% | 39 |
| SAGE@2014-07-18 | SAGE | 0.354% | -18.8% | 392 |
| NOG@2008-03-26 | NOG | -0.339% | 18.0% | 51 |
| LEAP@2005-06-29 | LEAP | -0.298% | 15.8% | 50 |
| APA@2004-01-02 | APA | -0.249% | 13.2% | 745 |
| KOG@2006-06-21 |  | 0.211% | -11.2% | 39 |
| WLL@2004-01-02 | WLL | 0.209% | -11.1% | 264 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-12-19 | PVA@2004-01-02 | PVA | -0.23107 | 19.2% | -4.4257% | 23.5% |  |
| 2014-12-17 | PVA@2004-01-02 | PVA | -0.22465 | 15.1% | -3.3838% | 18.0% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | 0.22246 | 14.7% | 3.2706% | -17.4% |  |
| 2014-12-08 | REXX@2007-07-25 | REXX | 0.15618 | -18.2% | -2.8442% | 15.1% |  |
| 2014-12-09 | PVA@2004-01-02 | PVA | -0.17917 | 14.4% | -2.5771% | 13.7% |  |
| 2014-11-28 | BBG@2004-12-10 | BBG | -0.10595 | -24.1% | 2.5494% | -13.5% |  |
| 2014-12-22 | REXX@2007-07-25 | REXX | 0.17106 | -14.5% | -2.4853% | 13.2% |  |
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.13310 | -18.5% | -2.4651% | 13.1% |  |
| 2014-12-17 | REXX@2007-07-25 | REXX | 0.17056 | 13.9% | 2.3661% | -12.6% |  |
| 2014-11-28 | CWEI@2004-01-02 | CWEI | -0.08256 | -25.6% | 2.1114% | -11.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.10 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **93,151**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
