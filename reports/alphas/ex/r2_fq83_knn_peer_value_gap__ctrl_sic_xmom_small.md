# r2_fq83_knn_peer_value_gap__ctrl_sic_xmom_small

__ctrl_sic_xmom outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2% / 12% / -17% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.08 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.24 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 4.1% |
| cost-model cost a year | 2.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.80% / -0.64% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.39 |
| residual Sharpe after momentum and reversal | 0.51 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.40 |
| rank IC x 100 | 0.01 | -0.02 |
| IC t-stat | 0.08 | -0.26 |
| P&L t-stat, gross, unsmoothed | 1.24 | 1.12 |
| Sharpe, gross, best-net half-life | 0.34 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.09 |
| best-net half-life | 2 | 2 |
| style R² | 0.39 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.51** | -0.16 | 0.02 | 0.04 |
| unsmoothed (h0) | 0.44 | 0.51 | -0.16 | 0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | -0.36 | -0.03 | 0.04 | -0.13 | -0.24 | 0.01 | -0.37 | 0.12 | 0.24 | 0.29 | 0.45 | 0.34 | -0.26 | 0.39 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.44 | 0.31% | 0.93% | 7.4% |
| 2 | 0.11 | 0.34 | 0.39% | 0.52% | 4.1% |
| 5 | 0.05 | 0.25 | 0.16% | 0.42% | 3.3% |
| 10 | -0.03 | 0.16 | -0.09% | 0.37% | 3.0% |
| 20 | -0.11 | 0.07 | -0.36% | 0.34% | 2.7% |
| 40 | -0.17 | 0.01 | -0.54% | 0.32% | 2.6% |
| 60 | -0.20 | -0.02 | -0.64% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.01 | 0.01 | -0.03 | -0.02 | -0.05 | -0.03 | -0.04 | -0.06 | -0.09 | -0.09 | -0.08 | -0.08 | -0.07 | -0.06 | -0.06 | -0.08 | -0.06 | -0.05 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 1.76 | 1.25 | 1.76 | 1.25 | 1.53 | 1.21 |
| 2013 | 0.17 | 0.22 | -0.24 | 0.22 | -0.24 | 0.15 | -0.16 |
| 2014 | 0.48 | 2.52 | 2.10 | 2.52 | 2.10 | 2.52 | 2.24 |
| 2015 | 0.06 | 1.54 | 1.07 | 1.54 | 1.07 | 1.51 | 1.21 |
| 2016 | 0.30 | 1.23 | 0.85 | 1.23 | 0.85 | 1.07 | 0.82 |
| 2017 | -0.29 | -0.89 | -1.28 | -0.89 | -1.28 | -1.00 | -1.25 |
| 2018 | -0.16 | -0.27 | -0.64 | -0.27 | -0.64 | -0.47 | -0.71 |
| 2019 | -0.49 | -0.46 | -0.85 | -0.46 | -0.85 | -0.74 | -0.99 |
| 2020 | -0.57 | -1.86 | -2.17 | -1.86 | -2.17 | -2.08 | -2.28 |
| 2021 | 0.19 | 1.87 | 1.66 | 1.87 | 1.66 | 2.00 | 1.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: -2% of the gross P&L (12% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.51% against 1.49%).
- Against the market: long side 2.05% a year (Sharpe 0.69), short side -0.55% (Sharpe -0.17; positive = its names lagged the market); long share 137%. Raw: long 9.93%, short -8.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.78% | 0.35 | 0.65 |
| mid | 49% | 0.73% | 0.37 | 0.33 |
| high | -2% | -0.02% | -0.03 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.154% | -10.3% | 562 |
| BOOT@2014-10-30 | BOOT | -0.140% | -9.4% | 1471 |
| NUVA@2004-05-13 | NUVA | 0.135% | 9.1% | 1580 |
| KLIC@2004-01-02 | KLIC | 0.119% | 8.0% | 2507 |
| SONC@2004-01-02 |  | -0.114% | -7.6% | 1679 |
| USNA@2004-01-02 | USNA | 0.112% | 7.5% | 2431 |
| BLNK@2018-02-14 | BLNK | -0.110% | -7.4% | 333 |
| ZGNX@2010-11-23 | ZGNX | -0.109% | -7.3% | 287 |
| SCSS@2004-01-02 | SNBR | 0.108% | 7.2% | 2368 |
| AAON@2004-01-02 | AAON | -0.106% | -7.1% | 2291 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00472 | 172.2% | -0.8129% | -5.5% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.01509 | 38.4% | -0.5799% | -3.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00392 | 130.0% | -0.5101% | -3.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00291 | 170.8% | -0.4978% | -3.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00329 | 151.2% | -0.4976% | -3.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00415 | 97.6% | -0.4047% | -2.7% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00544 | 65.2% | -0.3547% | -2.4% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00457 | -73.9% | 0.3376% | 2.3% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00650 | 51.7% | 0.3360% | 2.3% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.00569 | -57.2% | 0.3253% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.00 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **81,517**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
