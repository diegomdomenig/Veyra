# r2_fq83_knn_peer_value_gap__ctrl_sic_small

__ctrl_sic outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.88 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 12% / -25% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.35 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | 1.15% |
| daily turnover | 6.0% |
| cost-model cost a year | 3.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.75% / -0.59% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.55 |
| residual Sharpe after momentum and reversal | 0.88 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.54 |
| rank IC x 100 | -0.03 | -0.06 |
| IC t-stat | -0.35 | -0.64 |
| P&L t-stat, gross, unsmoothed | 1.61 | 1.63 |
| Sharpe, gross, best-net half-life | 0.55 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.32 |
| best-net half-life | 0 | 0 |
| style R² | 0.52 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.88** | -0.47 | 0.02 | 0.29 |
| unsmoothed (h0) | 0.55 | 0.88 | -0.47 | 0.02 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | -0.37 | -0.02 | 0.05 | -0.11 | -0.53 | -0.01 | -0.41 | 0.03 | 0.32 | 0.36 | 0.47 | 0.36 | -0.33 | 0.52 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 0.55 | 1.15% | 0.76% | 6.0% |
| 2 | 0.27 | 0.45 | 1.05% | 0.47% | 3.7% |
| 5 | 0.20 | 0.37 | 0.80% | 0.40% | 3.2% |
| 10 | 0.15 | 0.30 | 0.58% | 0.36% | 2.9% |
| 20 | 0.09 | 0.24 | 0.35% | 0.34% | 2.7% |
| 40 | 0.04 | 0.19 | 0.14% | 0.33% | 2.6% |
| 60 | -0.02 | 0.13 | -0.07% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | -0.05 | -0.08 | -0.07 | -0.09 | -0.07 | -0.08 | -0.10 | -0.12 | -0.10 | -0.10 | -0.12 | -0.13 | -0.13 | -0.12 | -0.13 | -0.12 | -0.11 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 1.96 | 1.56 | 1.96 | 1.56 | 1.96 | 1.56 |
| 2013 | 0.12 | 0.24 | -0.15 | 0.24 | -0.15 | 0.24 | -0.15 |
| 2014 | 0.33 | 2.35 | 2.01 | 2.35 | 2.01 | 2.35 | 2.01 |
| 2015 | -0.08 | 0.84 | 0.54 | 0.84 | 0.54 | 0.84 | 0.54 |
| 2016 | 0.42 | 1.55 | 1.24 | 1.55 | 1.24 | 1.55 | 1.24 |
| 2017 | -0.37 | -0.90 | -1.18 | -0.90 | -1.18 | -0.90 | -1.18 |
| 2018 | -0.26 | -0.20 | -0.47 | -0.20 | -0.47 | -0.20 | -0.47 |
| 2019 | -0.41 | 0.15 | -0.08 | 0.15 | -0.08 | 0.15 | -0.08 |
| 2020 | -0.48 | -0.76 | -0.96 | -0.76 | -0.96 | -0.76 | -0.96 |
| 2021 | 0.17 | 1.64 | 1.46 | 1.64 | 1.46 | 1.64 | 1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: 44% of the gross P&L (12% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 2.17% against 2.16%).
- Against the market: long side 2.75% a year (Sharpe 0.86), short side -0.59% (Sharpe -0.17; positive = its names lagged the market); long share 127%. Raw: long 10.64%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.20% | 0.50 | 0.64 |
| mid | 45% | 0.98% | 0.43 | 0.33 |
| high | -1% | -0.01% | -0.02 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.179% | -8.3% | 562 |
| NUVA@2004-05-13 | NUVA | 0.151% | 7.0% | 1580 |
| BOOT@2014-10-30 | BOOT | -0.137% | -6.3% | 1471 |
| BLNK@2018-02-14 | BLNK | -0.136% | -6.3% | 333 |
| USNA@2004-01-02 | USNA | 0.120% | 5.5% | 2431 |
| ZGNX@2010-11-23 | ZGNX | -0.119% | -5.5% | 287 |
| ZOLT@2004-01-02 |  | -0.117% | -5.4% | 543 |
| IHP@2004-01-02 | DIN | -0.114% | -5.3% | 2307 |
| SONC@2004-01-02 |  | -0.109% | -5.1% | 1679 |
| KLIC@2004-01-02 | KLIC | 0.106% | 4.9% | 2507 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00516 | 172.2% | -0.8892% | -4.1% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.01818 | 38.4% | -0.6989% | -3.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00359 | 151.2% | -0.5435% | -2.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00278 | 170.8% | -0.4751% | -2.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00376 | 97.6% | -0.3673% | -1.7% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00655 | 51.7% | 0.3385% | 1.6% |  |
| 2021-01-25 | AXK@2004-01-02 | AXDX | -0.00691 | 47.6% | -0.3291% | -1.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00375 | 87.7% | 0.3287% | 1.5% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00439 | -73.9% | 0.3247% | 1.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00472 | 68.6% | -0.3238% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.11 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **80,810**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
