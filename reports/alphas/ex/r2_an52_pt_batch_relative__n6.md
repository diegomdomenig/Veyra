# r2_an52_pt_batch_relative__n6

As main with batches of at least 6 companies.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.39** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.27 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.38 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8% / 28% / 35% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 1.80 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 1.23% |
| daily turnover | 2.4% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 0.59% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 43% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.02 | -0.19 |
| residual Sharpe after momentum and reversal | 0.27 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.26 |
| rank IC x 100 | 0.12 | 0.05 |
| IC t-stat | 1.80 | 0.65 |
| P&L t-stat, gross, unsmoothed | -0.05 | -0.48 |
| Sharpe, gross, best-net half-life | 0.39 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.39 | **0.27** | 0.29 | 0.03 | 0.10 |
| unsmoothed (h0) | -0.02 | -0.11 | 0.22 | -0.02 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | 0.07 | 0.00 | 0.01 | -0.03 | 0.29 | -0.04 | 0.16 | 0.08 | -0.18 | -0.14 | -0.15 | -0.11 | 0.13 | 0.12 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | -0.02 | -0.94% | 0.76% | 6.0% |
| 2 | -0.14 | 0.03 | -0.56% | 0.58% | 4.6% |
| 5 | -0.19 | -0.03 | -0.72% | 0.48% | 3.8% |
| 10 | -0.15 | -0.02 | -0.58% | 0.39% | 3.1% |
| 20 | -0.10 | 0.02 | -0.38% | 0.33% | 2.6% |
| 40 | 0.10 | 0.21 | 0.42% | 0.31% | 2.5% |
| 60 | 0.29 | 0.39 | 1.23% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.13 | 0.11 | 0.14 | 0.09 | 0.14 | 0.15 | 0.11 | 0.09 | 0.09 | 0.06 | 0.04 | 0.00 | -0.02 | -0.07 | 0.01 | 0.02 | -0.01 | -0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 1.14 | 0.93 | 1.76 | 1.43 | 1.14 | 0.93 |
| 2013 | 0.15 | -0.23 | -0.48 | -0.62 | -0.91 | -0.23 | -0.48 |
| 2014 | -2.96 | -1.43 | -1.47 | -1.14 | -1.16 | -1.43 | -1.47 |
| 2015 | nan | 1.30 | 1.23 | n/a | n/a | 1.30 | 1.23 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.34 | -0.44 | -0.59 | -0.09 | -0.34 | -0.44 | -0.59 |
| 2019 | 0.23 | 0.64 | 0.47 | -0.44 | -0.65 | 0.64 | 0.47 |
| 2020 | 0.21 | 0.65 | 0.47 | 1.07 | 0.67 | 0.65 | 0.47 |
| 2021 | 0.17 | 1.30 | 1.08 | -0.71 | -1.19 | 1.30 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.39

- Top 1% of name-days: 8% of the gross P&L (28% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.60% against 1.67%).
- Against the market: long side 1.04% a year (Sharpe 0.22), short side 0.59% (Sharpe 0.10; positive = its names lagged the market); long share 64%. Raw: long 6.54%, short -4.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.13% | 0.10 | 0.05 |
| mid | 23% | 0.39% | 0.10 | 0.15 |
| high | 69% | 1.15% | 0.49 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRZO@2004-01-02 | CRZO | 0.635% | 38.0% | 124 |
| WLL@2004-01-02 | WLL | 0.287% | 17.2% | 926 |
| PVA@2004-01-02 | PVA | 0.243% | 14.5% | 165 |
| SYRG@2011-07-27 | SYRG | 0.232% | 13.8% | 124 |
| CXO@2007-08-03 |  | -0.227% | -13.6% | 1110 |
| MUR@2004-01-02 | MUR | -0.209% | -12.5% | 810 |
| PETD@2004-01-02 | PDCE | -0.194% | -11.6% | 682 |
| LEAP@2005-06-29 | LEAP | -0.194% | -11.6% | 342 |
| SM@2004-01-02 | SM | 0.188% | 11.2% | 812 |
| XEC@2004-01-02 |  | -0.178% | -10.6% | 1309 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-12-19 | PVA@2004-01-02 | PVA | -0.19739 | 19.2% | -3.7807% | -22.6% |  |
| 2014-12-17 | PVA@2004-01-02 | PVA | -0.19960 | 15.1% | -3.0065% | -18.0% |  |
| 2014-12-19 | SYRG@2011-07-27 | SYRG | 0.24957 | 8.5% | 2.1297% | 12.7% |  |
| 2015-02-04 | SYRG@2011-07-27 | SYRG | 0.28358 | -7.3% | -2.0778% | -12.4% |  |
| 2015-04-29 | PVA@2004-01-02 | PVA | -0.20005 | 9.6% | -1.9174% | -11.5% |  |
| 2015-03-12 | PVA@2004-01-02 | PVA | -0.21278 | 9.0% | -1.9134% | -11.5% |  |
| 2015-03-23 | PVA@2004-01-02 | PVA | -0.22174 | -8.2% | 1.8285% | 10.9% |  |
| 2015-04-02 | PVA@2004-01-02 | PVA | -0.22556 | 8.0% | -1.8018% | -10.8% |  |
| 2015-02-02 | PVA@2004-01-02 | PVA | -0.18839 | 9.4% | -1.7758% | -10.6% |  |
| 2015-01-28 | PVA@2004-01-02 | PVA | -0.19902 | -8.8% | 1.7419% | 10.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: 1661% of the gross P&L (19% of the absolute contributions); top 10 names: 1469%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.12% against -0.07%).
- Against the market: long side 0.52% a year (Sharpe 0.14), short side -0.63% (Sharpe -0.14; positive = its names lagged the market); long share -457%. Raw: long 4.78%, short -4.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 818% | -0.58% | -0.27 | 0.04 |
| mid | -663% | 0.47% | 0.15 | 0.11 |
| high | -54% | 0.04% | 0.02 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TEN@2004-01-02 | TEN | -0.733% | 1039.8% | 161 |
| PVA@2004-01-02 | PVA | -0.617% | 875.3% | 69 |
| LEAP@2005-06-29 | LEAP | -0.421% | 596.4% | 72 |
| WLL@2004-01-02 | WLL | 0.299% | -424.0% | 289 |
| CXO@2007-08-03 |  | -0.280% | 396.4% | 500 |
| CRZO@2004-01-02 | CRZO | 0.255% | -362.1% | 4 |
| CLB@2004-01-02 | CLB | 0.233% | -330.4% | 286 |
| SYRG@2011-07-27 | SYRG | 0.223% | -315.7% | 4 |
| FST@2004-01-02 | FST | 0.221% | -313.6% | 112 |
| BLUE@2013-06-19 | BLUE | -0.216% | 306.8% | 314 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-12-19 | PVA@2004-01-02 | PVA | -0.18605 | 19.2% | -3.5634% | 505.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.03110 | 112.4% | -3.4963% | 496.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.03496 | 87.0% | 3.0412% | -431.7% |  |
| 2014-12-17 | PVA@2004-01-02 | PVA | -0.19960 | 15.1% | -3.0065% | 426.7% |  |
| 2019-09-09 | TEN@2004-01-02 | TEN | -0.18519 | 13.9% | -2.5792% | 366.1% |  |
| 2019-09-05 | TEN@2004-01-02 | TEN | -0.14029 | 17.7% | -2.4795% | 351.9% |  |
| 2014-12-19 | SYRG@2011-07-27 | SYRG | 0.25957 | 8.5% | 2.2150% | -314.4% |  |
| 2014-12-19 | CRK@2004-01-02 | CRK | -0.08407 | 22.5% | -1.8951% | 269.0% |  |
| 2014-12-17 | CRZO@2004-01-02 | CRZO | 0.13189 | 12.2% | 1.6035% | -227.6% |  |
| 2014-12-17 | CRK@2004-01-02 | CRK | -0.06399 | 23.6% | -1.5131% | 214.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.40 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **92,927**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
