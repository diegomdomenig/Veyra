# r2_fq83_knn_peer_value_gap__evrev_k10_small

__evrev with the 10 nearest firms, outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.82 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.50 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 12% / -1% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.75 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 7.4% |
| cost-model cost a year | 4.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.89% / -0.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.54 | 0.58 |
| residual Sharpe after momentum and reversal | 0.82 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.50 |
| rank IC x 100 | -0.06 | -0.13 |
| IC t-stat | -0.75 | -1.35 |
| P&L t-stat, gross, unsmoothed | 1.61 | 1.69 |
| Sharpe, gross, best-net half-life | 0.54 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.29 |
| best-net half-life | 0 | 0 |
| style R² | 0.50 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.82** | -0.42 | 0.10 | 0.34 |
| unsmoothed (h0) | 0.54 | 0.82 | -0.42 | 0.10 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.11 | -0.27 | 0.02 | 0.02 | -0.02 | -0.57 | -0.11 | -0.39 | -0.01 | 0.26 | 0.42 | 0.39 | 0.40 | -0.22 | 0.50 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.54 | 0.62% | 0.93% | 7.4% |
| 2 | 0.19 | 0.43 | 0.62% | 0.55% | 4.4% |
| 5 | 0.16 | 0.37 | 0.52% | 0.45% | 3.6% |
| 10 | 0.13 | 0.33 | 0.44% | 0.39% | 3.1% |
| 20 | 0.12 | 0.31 | 0.40% | 0.35% | 2.8% |
| 40 | 0.11 | 0.29 | 0.35% | 0.32% | 2.6% |
| 60 | 0.08 | 0.26 | 0.26% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.08 | -0.10 | -0.09 | -0.08 | -0.08 | -0.09 | -0.10 | -0.12 | -0.14 | -0.15 | -0.14 | -0.15 | -0.15 | -0.16 | -0.16 | -0.15 | -0.17 | -0.16 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 1.40 | 0.87 | 1.40 | 0.87 | 1.40 | 0.87 |
| 2013 | 0.20 | 0.01 | -0.51 | 0.01 | -0.51 | 0.01 | -0.51 |
| 2014 | 0.22 | 1.67 | 1.23 | 1.67 | 1.23 | 1.67 | 1.23 |
| 2015 | -0.38 | -0.04 | -0.39 | -0.04 | -0.39 | -0.04 | -0.39 |
| 2016 | 0.28 | 1.75 | 1.39 | 1.75 | 1.39 | 1.75 | 1.39 |
| 2017 | -0.05 | 0.24 | -0.18 | 0.24 | -0.18 | 0.24 | -0.18 |
| 2018 | -0.43 | -0.29 | -0.69 | -0.29 | -0.69 | -0.29 | -0.69 |
| 2019 | -0.37 | -0.16 | -0.46 | -0.16 | -0.46 | -0.16 | -0.46 |
| 2020 | -0.57 | -0.04 | -0.32 | -0.04 | -0.32 | -0.04 | -0.32 |
| 2021 | 0.29 | 1.42 | 1.13 | 1.42 | 1.13 | 1.42 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: 68% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.62% against 1.80%).
- Against the market: long side 1.89% a year (Sharpe 0.59), short side -0.09% (Sharpe -0.03; positive = its names lagged the market); long share 105%. Raw: long 9.78%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.21% | 0.11 | 0.63 |
| mid | 51% | 0.92% | 0.46 | 0.34 |
| high | 37% | 0.67% | 0.75 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.148% | -8.2% | 541 |
| NUVA@2004-05-13 | NUVA | 0.113% | 6.3% | 1580 |
| KLIC@2004-01-02 | KLIC | 0.095% | 5.2% | 2507 |
| ZOLT@2004-01-02 |  | -0.092% | -5.1% | 543 |
| USNA@2004-01-02 | USNA | 0.086% | 4.8% | 2420 |
| COKE@2004-01-02 | COKE | 0.080% | 4.5% | 2422 |
| CWEI@2004-01-02 |  | -0.080% | -4.4% | 1275 |
| IBP@2014-02-13 | IBP | -0.077% | -4.3% | 1300 |
| AAON@2004-01-02 | AAON | -0.077% | -4.3% | 2280 |
| KBH@2004-01-02 | KBH | 0.076% | 4.2% | 2274 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00395 | 170.8% | 0.6754% | 3.7% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.01702 | 38.4% | -0.6541% | -3.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00384 | 151.2% | -0.5800% | -3.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00207 | 230.9% | 0.4774% | 2.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00310 | 130.0% | 0.4033% | 2.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00413 | 97.6% | 0.4028% | 2.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00278 | 130.4% | 0.3632% | 2.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00391 | -84.5% | -0.3309% | -1.8% | yes |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00175 | 168.1% | 0.2934% | 1.6% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00351 | -82.8% | -0.2903% | -1.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.17 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **81,783**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
