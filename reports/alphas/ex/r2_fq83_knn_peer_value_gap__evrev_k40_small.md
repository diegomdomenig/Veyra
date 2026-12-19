# r2_fq83_knn_peer_value_gap__evrev_k40_small

__evrev with the 40 nearest firms, outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.97 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.00 |
| IC t-stat (Newey-West, 10 lags) | 0.01 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.70 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 1.16% |
| daily turnover | 4.0% |
| cost-model cost a year | 2.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.86% / 0.06% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.61 |
| residual Sharpe after momentum and reversal | 0.97 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.55 |
| rank IC x 100 | 0.00 | -0.07 |
| IC t-stat | 0.01 | -0.63 |
| P&L t-stat, gross, unsmoothed | 1.70 | 1.75 |
| Sharpe, gross, best-net half-life | 0.51 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.36 |
| best-net half-life | 2 | 0 |
| style R² | 0.59 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.97** | -0.50 | 0.06 | 0.37 |
| unsmoothed (h0) | 0.59 | 0.97 | -0.50 | 0.06 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.10 | -0.33 | 0.02 | 0.00 | -0.06 | -0.59 | -0.02 | -0.43 | 0.02 | 0.31 | 0.46 | 0.46 | 0.45 | -0.28 | 0.59 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 0.59 | 1.11% | 0.87% | 6.9% |
| 2 | 0.31 | 0.51 | 1.16% | 0.50% | 4.0% |
| 5 | 0.28 | 0.46 | 1.05% | 0.41% | 3.3% |
| 10 | 0.25 | 0.42 | 0.93% | 0.37% | 2.9% |
| 20 | 0.23 | 0.39 | 0.84% | 0.34% | 2.7% |
| 40 | 0.19 | 0.35 | 0.69% | 0.32% | 2.5% |
| 60 | 0.14 | 0.30 | 0.52% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.01 | -0.02 | -0.02 | -0.02 | -0.03 | -0.04 | -0.03 | -0.05 | -0.07 | -0.08 | -0.08 | -0.07 | -0.08 | -0.10 | -0.10 | -0.11 | -0.11 | -0.12 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 1.86 | 1.38 | 1.86 | 1.38 | 1.70 | 1.38 |
| 2013 | 0.33 | 0.97 | 0.52 | 0.97 | 0.52 | 0.96 | 0.64 |
| 2014 | 0.26 | 1.63 | 1.26 | 1.63 | 1.26 | 1.60 | 1.35 |
| 2015 | -0.46 | -0.24 | -0.52 | -0.24 | -0.52 | -0.38 | -0.57 |
| 2016 | 0.53 | 2.03 | 1.74 | 2.03 | 1.74 | 2.00 | 1.80 |
| 2017 | 0.00 | -0.28 | -0.60 | -0.28 | -0.60 | -0.47 | -0.69 |
| 2018 | -0.31 | -0.30 | -0.63 | -0.30 | -0.63 | -0.38 | -0.61 |
| 2019 | -0.63 | -0.56 | -0.82 | -0.56 | -0.82 | -0.70 | -0.88 |
| 2020 | -0.49 | 0.06 | -0.18 | 0.06 | -0.18 | 0.01 | -0.15 |
| 2021 | 0.45 | 1.69 | 1.44 | 1.69 | 1.44 | 1.67 | 1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: 43% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 2.09% against 2.22%).
- Against the market: long side 2.12% a year (Sharpe 0.64), short side 0.10% (Sharpe 0.03; positive = its names lagged the market); long share 96%. Raw: long 10.01%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.32% | 0.15 | 0.63 |
| mid | 58% | 1.28% | 0.58 | 0.34 |
| high | 28% | 0.62% | 0.69 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.144% | -6.5% | 541 |
| MGNX@2013-10-10 | MGNX | 0.107% | 4.8% | 1724 |
| ZOLT@2004-01-02 |  | -0.101% | -4.6% | 543 |
| NUVA@2004-05-13 | NUVA | 0.099% | 4.4% | 1580 |
| KLIC@2004-01-02 | KLIC | 0.099% | 4.4% | 2507 |
| USNA@2004-01-02 | USNA | 0.090% | 4.1% | 2420 |
| KBH@2004-01-02 | KBH | 0.089% | 4.0% | 2274 |
| NSI@2004-05-11 |  | -0.088% | -3.9% | 1745 |
| AAON@2004-01-02 | AAON | -0.087% | -3.9% | 2280 |
| ITMN@2004-01-02 | ITMN | 0.087% | 3.9% | 480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.01767 | 38.4% | -0.6792% | -3.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00392 | 168.1% | -0.6582% | -3.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00259 | 230.9% | 0.5970% | 2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00339 | 170.8% | 0.5791% | 2.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00356 | 151.2% | -0.5381% | -2.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00399 | 130.4% | 0.5200% | 2.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00309 | 130.0% | 0.4020% | 1.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00229 | 172.2% | -0.3947% | -1.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00412 | 83.0% | 0.3414% | 1.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00373 | 88.3% | 0.3294% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.07 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **81,839**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
