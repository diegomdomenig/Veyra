# r2_an52_pt_batch_relative

Who was raised more than its batch-mates (Benzinga analyst items, G6 base chain): a batch is one named broker's target changes in one known session on companies of one 2-digit SIC, at least 4 companies; x = (dT - batch mean) / max(batch sd, 0.02) clipped to +-3, DECAY(x, k, 42) from row k; overlaps summed; gated z.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.34 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.47 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 29% / 28% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.13 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0063 / 2.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 1.05% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 1.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 56% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.31 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.02 | -0.02 |
| residual Sharpe after momentum and reversal | 0.34 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.36 |
| rank IC x 100 | 0.13 | 0.07 |
| IC t-stat | 2.13 | 1.09 |
| P&L t-stat, gross, unsmoothed | 0.05 | -0.05 |
| Sharpe, gross, best-net half-life | 0.43 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.34** | 0.32 | -0.03 | 0.16 |
| unsmoothed (h0) | 0.02 | -0.03 | 0.24 | -0.08 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | 0.04 | 0.03 | -0.02 | -0.05 | 0.38 | 0.03 | 0.18 | 0.10 | -0.20 | -0.18 | -0.18 | -0.13 | 0.14 | 0.18 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.02 | -1.07% | 0.99% | 7.8% |
| 2 | -0.10 | 0.12 | -0.41% | 0.75% | 6.0% |
| 5 | 0.06 | 0.25 | 0.24% | 0.63% | 5.0% |
| 10 | 0.16 | 0.32 | 0.63% | 0.52% | 4.1% |
| 20 | 0.22 | 0.38 | 0.83% | 0.41% | 3.3% |
| 40 | 0.22 | 0.36 | 0.79% | 0.35% | 2.8% |
| 60 | 0.29 | 0.43 | 1.05% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.15 | 0.12 | 0.14 | 0.13 | 0.15 | 0.13 | 0.13 | 0.11 | 0.11 | 0.13 | 0.14 | 0.13 | 0.16 | 0.14 | 0.10 | 0.15 | 0.12 | 0.13 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.34 | 0.10 | 0.28 | -0.22 | 0.34 | 0.10 |
| 2013 | 0.01 | 0.57 | 0.31 | -0.35 | -0.79 | 0.57 | 0.31 |
| 2014 | 0.21 | 0.66 | 0.55 | -0.08 | -0.20 | 0.66 | 0.55 |
| 2015 | -1.35 | 1.11 | 1.00 | -1.54 | -1.59 | 1.11 | 1.00 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.08 | -0.27 | -0.46 | -0.29 | -0.62 | -0.27 | -0.46 |
| 2019 | 0.07 | -0.18 | -0.36 | 0.88 | 0.45 | -0.18 | -0.36 |
| 2020 | 0.28 | 0.46 | 0.26 | 0.82 | 0.38 | 0.46 | 0.26 |
| 2021 | 0.31 | 0.92 | 0.70 | -0.34 | -0.85 | 0.92 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: 22% of the gross P&L (29% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.67% against 1.57%).
- Against the market: long side 0.21% a year (Sharpe 0.04), short side 1.34% (Sharpe 0.24; positive = its names lagged the market); long share 14%. Raw: long 6.92%, short -5.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.45% | 0.20 | 0.06 |
| mid | 33% | 0.52% | 0.21 | 0.18 |
| high | 39% | 0.61% | 0.25 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NOG@2008-03-26 | NOG | -0.539% | -34.3% | 192 |
| SYRG@2011-07-27 | SYRG | 0.376% | 23.9% | 192 |
| TWTR@2013-11-07 | TWTR | 0.262% | 16.6% | 926 |
| BBG@2004-12-10 | BBG | 0.258% | 16.4% | 760 |
| BCEI@2011-12-15 |  | 0.257% | 16.3% | 833 |
| KOG@2006-06-21 |  | 0.252% | 16.0% | 49 |
| CXO@2007-08-03 |  | -0.251% | -16.0% | 1365 |
| NBL@2004-01-02 |  | -0.191% | -12.1% | 1067 |
| DHI@2004-01-02 | DHI | 0.183% | 11.6% | 1219 |
| LEAP@2005-06-29 |  | -0.172% | -10.9% | 363 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.15934 | -18.5% | -2.9512% | -18.8% |  |
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.17927 | 14.8% | 2.6462% | 16.8% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | 0.17617 | 14.7% | 2.5902% | 16.5% |  |
| 2014-11-28 | NOG@2008-03-26 | NOG | 0.12225 | -19.4% | -2.3702% | -15.1% |  |
| 2014-12-16 | SYRG@2011-07-27 | SYRG | 0.18556 | 11.8% | 2.1904% | 13.9% |  |
| 2014-10-27 | SYRG@2011-07-27 | SYRG | 0.18134 | -11.6% | -2.1001% | -13.4% |  |
| 2014-11-28 | BBG@2004-12-10 | BBG | -0.07254 | -24.1% | 1.7455% | 11.1% |  |
| 2014-12-19 | SYRG@2011-07-27 | SYRG | 0.19574 | 8.5% | 1.6703% | 10.6% |  |
| 2014-11-28 | PETD@2004-01-02 | PDCE | -0.06803 | -23.4% | 1.5925% | 10.1% |  |
| 2014-12-04 | SYRG@2011-07-27 | SYRG | 0.16097 | -9.5% | -1.5331% | -9.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: -596% of the gross P&L (21% of the absolute contributions); top 10 names: -1303%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.10% against 0.06%).
- Against the market: long side -0.58% a year (Sharpe -0.12), short side 0.60% (Sharpe 0.10; positive = its names lagged the market); long share -3180%. Raw: long 5.01%, short -4.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -391% | -0.23% | -0.10 | 0.05 |
| mid | -563% | -0.34% | -0.10 | 0.13 |
| high | 1054% | 0.63% | 0.23 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NOG@2008-03-26 | NOG | -0.674% | -1123.2% | 51 |
| PVA@2004-01-02 | PVA | -0.549% | -914.1% | 131 |
| BBG@2004-12-10 | BBG | 0.421% | 701.7% | 177 |
| LEAP@2005-06-29 | LEAP | -0.386% | -642.7% | 92 |
| OAS@2010-06-17 | OAS | -0.272% | -453.7% | 167 |
| KOG@2006-06-21 |  | 0.260% | 433.4% | 39 |
| SAGE@2014-07-18 | SAGE | 0.260% | 432.3% | 387 |
| BLUE@2013-06-19 | BLUE | -0.205% | -340.9% | 333 |
| CRZO@2004-01-02 | CRZO | 0.181% | 302.1% | 63 |
| WLL@2004-01-02 | WLL | 0.181% | 302.0% | 361 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-12-19 | PVA@2004-01-02 | PVA | -0.18605 | 19.2% | -3.5634% | -594.2% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | 0.23610 | 14.7% | 3.4712% | 578.9% |  |
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.18079 | -18.5% | -3.3485% | -558.4% |  |
| 2014-12-17 | PVA@2004-01-02 | PVA | -0.19960 | 15.1% | -3.0065% | -501.4% |  |
| 2014-12-09 | PVA@2004-01-02 | PVA | -0.19553 | 14.4% | -2.8125% | -469.0% |  |
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.17854 | 14.8% | 2.6354% | 439.5% |  |
| 2014-11-28 | NOG@2008-03-26 | NOG | 0.13576 | -19.4% | -2.6320% | -438.9% |  |
| 2014-12-19 | SYRG@2011-07-27 | SYRG | 0.25957 | 8.5% | 2.2150% | 369.4% |  |
| 2014-10-27 | SYRG@2011-07-27 | SYRG | 0.18041 | -11.6% | -2.0893% | -348.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01784 | 112.4% | -2.0055% | -334.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.27 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **92,871**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
