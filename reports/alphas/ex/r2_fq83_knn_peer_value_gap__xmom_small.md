# r2_fq83_knn_peer_value_gap__xmom_small

__xmom outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 12% / 18% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.17 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 4.6% |
| cost-model cost a year | 2.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.64% / -0.63% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.42 |
| residual Sharpe after momentum and reversal | 0.38 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.39 |
| rank IC x 100 | 0.01 | -0.06 |
| IC t-stat | 0.17 | -0.89 |
| P&L t-stat, gross, unsmoothed | 1.33 | 1.23 |
| Sharpe, gross, best-net half-life | 0.34 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.06 |
| best-net half-life | 2 | 2 |
| style R² | 0.23 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.38** | -0.05 | 0.10 | 0.02 |
| unsmoothed (h0) | 0.45 | 0.38 | -0.05 | 0.10 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.25 | -0.00 | -0.00 | -0.03 | -0.11 | -0.08 | -0.26 | 0.11 | 0.14 | 0.26 | 0.34 | 0.29 | -0.11 | 0.23 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.45 | 0.02% | 1.09% | 8.7% |
| 2 | 0.06 | 0.34 | 0.19% | 0.58% | 4.6% |
| 5 | 0.02 | 0.26 | 0.05% | 0.45% | 3.6% |
| 10 | -0.05 | 0.17 | -0.14% | 0.38% | 3.1% |
| 20 | -0.11 | 0.10 | -0.31% | 0.34% | 2.7% |
| 40 | -0.16 | 0.04 | -0.45% | 0.31% | 2.5% |
| 60 | -0.19 | 0.01 | -0.52% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.00 | -0.00 | -0.03 | -0.02 | -0.04 | -0.04 | -0.06 | -0.07 | -0.09 | -0.10 | -0.09 | -0.09 | -0.10 | -0.10 | -0.10 | -0.10 | -0.11 | -0.12 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 1.83 | 1.26 | 1.83 | 1.26 | 1.54 | 1.20 |
| 2013 | 0.04 | 0.06 | -0.53 | 0.06 | -0.53 | -0.05 | -0.42 |
| 2014 | 0.33 | 2.04 | 1.56 | 2.04 | 1.56 | 1.99 | 1.69 |
| 2015 | -0.08 | 0.87 | 0.29 | 0.87 | 0.29 | 0.86 | 0.49 |
| 2016 | 0.29 | 1.18 | 0.70 | 1.18 | 0.70 | 0.91 | 0.61 |
| 2017 | -0.12 | -0.29 | -0.76 | -0.29 | -0.76 | -0.43 | -0.72 |
| 2018 | -0.25 | -0.71 | -1.22 | -0.71 | -1.22 | -0.85 | -1.16 |
| 2019 | -0.49 | -1.57 | -2.12 | -1.57 | -2.12 | -1.79 | -2.13 |
| 2020 | -0.30 | -0.70 | -1.06 | -0.70 | -1.06 | -0.83 | -1.06 |
| 2021 | 0.30 | 1.93 | 1.64 | 1.93 | 1.64 | 1.97 | 1.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: 7% of the gross P&L (12% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.34% against 1.36%).
- Against the market: long side 1.86% a year (Sharpe 0.65), short side -0.51% (Sharpe -0.17; positive = its names lagged the market); long share 137%. Raw: long 9.75%, short -8.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.30% | 0.14 | 0.65 |
| mid | 64% | 0.88% | 0.48 | 0.33 |
| high | 14% | 0.19% | 0.27 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.209% | -15.4% | 541 |
| KLIC@2004-01-02 | KLIC | 0.148% | 10.9% | 2507 |
| USNA@2004-01-02 | USNA | 0.137% | 10.1% | 2420 |
| FLGT@2016-09-29 | FLGT | 0.136% | 10.0% | 421 |
| NUVA@2004-05-13 | NUVA | 0.133% | 9.8% | 1580 |
| COKE@2004-01-02 | COKE | 0.116% | 8.5% | 2422 |
| AAON@2004-01-02 | AAON | -0.109% | -8.0% | 2280 |
| ZGNX@2010-11-23 | ZGNX | -0.103% | -7.5% | 287 |
| BLNK@2018-02-14 | BLNK | -0.100% | -7.3% | 313 |
| REGI@2012-01-19 | REGI | 0.099% | 7.3% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00538 | 151.2% | -0.8135% | -6.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00444 | 172.2% | -0.7648% | -5.6% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.01550 | 38.4% | -0.5958% | -4.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00572 | 68.6% | -0.3921% | -2.9% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00581 | 65.2% | -0.3786% | -2.8% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00487 | -73.9% | 0.3598% | 2.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00210 | 170.8% | 0.3595% | 2.6% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00473 | 75.0% | -0.3543% | -2.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00362 | 97.6% | -0.3533% | -2.6% |  |
| 2019-02-22 | DPLO@2014-10-10 | DPLO | -0.00626 | -56.4% | 0.3531% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.08 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **81,447**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
