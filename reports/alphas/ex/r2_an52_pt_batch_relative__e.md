# r2_an52_pt_batch_relative__e

As main with e = dT - gapP (route (c) items: the change in the broker's stated upside since its previous target) in place of dT.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 21% / 50% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.00 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0058 / 1.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.38 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | 1.64% |
| daily turnover | 6.8% |
| cost-model cost a year | 3.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 2.12% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 48% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.44.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.56 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.88 | 0.55 |
| residual Sharpe after momentum and reversal | 0.89 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.66 |
| rank IC x 100 | 0.06 | 0.07 |
| IC t-stat | 1.00 | 1.20 |
| P&L t-stat, gross, unsmoothed | 2.38 | 1.71 |
| Sharpe, gross, best-net half-life | 0.88 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.39 |
| best-net half-life | 0 | 10 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.89** | -0.06 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.88 | 0.89 | -0.06 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.04 | -0.04 | 0.00 | 0.01 | 0.03 | -0.08 | -0.02 | -0.03 | -0.06 | 0.02 | 0.03 | 0.06 | 0.01 | -0.02 | 0.02 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.55 | 0.88 | 1.64% | 0.86% | 6.8% |
| 2 | 0.46 | 0.72 | 1.40% | 0.65% | 5.2% |
| 5 | 0.44 | 0.66 | 1.41% | 0.56% | 4.4% |
| 10 | 0.49 | 0.67 | 1.58% | 0.46% | 3.6% |
| 20 | 0.24 | 0.41 | 0.78% | 0.37% | 3.0% |
| 40 | 0.06 | 0.21 | 0.19% | 0.33% | 2.6% |
| 60 | 0.04 | 0.18 | 0.12% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.01 | 0.01 | 0.00 | 0.02 | 0.02 | 0.03 | -0.00 | -0.02 | -0.05 | -0.05 | 0.01 | -0.00 | 0.03 | -0.01 | -0.01 | -0.01 | -0.01 | 0.01 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 0.09 | -0.11 | 0.09 | -0.11 | 0.09 | -0.11 |
| 2013 | 0.24 | -0.45 | -1.02 | -0.45 | -1.02 | -0.45 | -1.02 |
| 2014 | 0.10 | 2.94 | 2.77 | 2.94 | 2.77 | 2.94 | 2.77 |
| 2015 | -0.03 | 0.82 | 0.73 | 0.82 | 0.73 | 0.82 | 0.73 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.29 | 1.14 | 0.82 | 1.14 | 0.82 | 1.14 | 0.82 |
| 2019 | -0.33 | 0.13 | -0.28 | 0.13 | -0.28 | 0.13 | -0.28 |
| 2020 | 0.09 | 2.13 | 1.48 | 2.13 | 1.48 | 2.13 | 1.48 |
| 2021 | 0.07 | 0.48 | -0.19 | 0.48 | -0.19 | 0.48 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: 74% of the gross P&L (21% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 2.75% against 2.62%).
- Against the market: long side 0.47% a year (Sharpe 0.10), short side 2.12% (Sharpe 0.40; positive = its names lagged the market); long share 18%. Raw: long 5.83%, short -3.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.14% | -0.11 | 0.04 |
| mid | 75% | 1.96% | 0.96 | 0.11 |
| high | 31% | 0.80% | 0.35 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 |  | 0.958% | 36.6% | 396 |
| PVA@2004-01-02 | PVA | 0.546% | 20.9% | 18 |
| NOG@2008-03-26 | NOG | -0.478% | -18.3% | 51 |
| BAS@2005-12-09 | BAS | 0.383% | 14.6% | 16 |
| BBG@2004-12-10 | BBG | -0.278% | -10.6% | 39 |
| LEAP@2005-06-29 | LEAP | -0.270% | -10.3% | 50 |
| CRK@2004-01-02 | CRK | -0.246% | -9.4% | 18 |
| OAS@2010-06-17 | OAS | 0.238% | 9.1% | 125 |
| TEN@2004-01-02 | TEN | 0.227% | 8.7% | 138 |
| REXX@2007-07-25 | REXX | 0.221% | 8.5% | 60 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-12-19 | CRK@2004-01-02 | CRK | -0.16127 | 22.5% | -3.6355% | -13.9% |  |
| 2014-12-19 | PVA@2004-01-02 | PVA | 0.18569 | 19.2% | 3.5565% | 13.6% |  |
| 2014-12-17 | CRK@2004-01-02 | CRK | -0.14246 | 23.6% | -3.3687% | -12.9% |  |
| 2014-11-28 | BCEI@2011-12-15 | BCEI | -0.12173 | -23.7% | 2.8838% | 11.0% |  |
| 2014-12-08 | REXX@2007-07-25 | REXX | -0.15611 | -18.2% | 2.8429% | 10.9% |  |
| 2014-12-19 | BAS@2005-12-09 | BAS | 0.09623 | 25.5% | 2.4511% | 9.4% |  |
| 2014-12-17 | PVA@2004-01-02 | PVA | 0.15919 | 15.1% | 2.3979% | 9.2% |  |
| 2014-12-18 | CRK@2004-01-02 | CRK | -0.14665 | -13.9% | 2.0338% | 7.8% |  |
| 2014-12-04 | BCEI@2011-12-15 | BCEI | -0.13730 | -14.0% | 1.9191% | 7.3% |  |
| 2014-12-09 | CRK@2004-01-02 | CRK | -0.12121 | 15.0% | -1.8203% | -7.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.09 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **92,969**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
