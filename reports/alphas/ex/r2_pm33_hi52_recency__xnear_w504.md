# r2_pm33_hi52_recency__xnear_w504

__xnear on the 504-session high.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.82 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 13% / 2% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 3.24 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 3.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.71 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.83% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.64 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.87 | 0.64 |
| residual Sharpe after momentum and reversal | 0.64 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.57 |
| rank IC x 100 | 0.34 | 0.30 |
| IC t-stat | 3.24 | 2.32 |
| P&L t-stat, gross, unsmoothed | 2.71 | 2.00 |
| Sharpe, gross, best-net half-life | 0.85 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.37 |
| best-net half-life | 2 | 2 |
| style R² | 0.48 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.64** | 0.22 | 0.09 | 0.31 |
| unsmoothed (h0) | 0.87 | 0.64 | 0.22 | 0.09 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.16 | 0.32 | -0.07 | -0.04 | 0.23 | 0.53 | -0.16 | 0.48 | -0.14 | -0.26 | -0.22 | -0.25 | -0.25 | 0.29 | 0.48 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.35 | 0.87 | 0.67% | 0.73% | 5.8% |
| 2 | 0.47 | 0.85 | 0.88% | 0.46% | 3.6% |
| 5 | 0.46 | 0.81 | 0.85% | 0.39% | 3.1% |
| 10 | 0.40 | 0.72 | 0.73% | 0.35% | 2.8% |
| 20 | 0.29 | 0.60 | 0.54% | 0.32% | 2.5% |
| 40 | 0.22 | 0.51 | 0.41% | 0.30% | 2.3% |
| 60 | 0.21 | 0.49 | 0.39% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.33 | 0.32 | 0.32 | 0.31 | 0.31 | 0.30 | 0.29 | 0.28 | 0.29 | 0.29 | 0.29 | 0.28 | 0.27 | 0.27 | 0.27 | 0.27 | 0.26 | 0.25 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.79 | 0.07 | 0.79 | 0.07 | 0.72 | 0.19 |
| 2013 | 0.05 | -0.02 | -0.85 | -0.02 | -0.85 | 0.17 | -0.42 |
| 2014 | 0.09 | 0.18 | -0.50 | 0.18 | -0.50 | 0.14 | -0.33 |
| 2015 | 0.91 | 1.41 | 0.86 | 1.41 | 0.86 | 1.36 | 0.94 |
| 2016 | -0.39 | -0.62 | -1.04 | -0.62 | -1.04 | -0.62 | -0.94 |
| 2017 | 0.76 | 2.17 | 1.47 | 2.17 | 1.47 | 2.15 | 1.63 |
| 2018 | 0.34 | 0.30 | -0.25 | 0.30 | -0.25 | 0.25 | -0.13 |
| 2019 | 0.24 | -0.20 | -0.62 | -0.20 | -0.62 | -0.22 | -0.54 |
| 2020 | 0.56 | 2.52 | 2.08 | 2.52 | 2.08 | 2.42 | 2.08 |
| 2021 | 0.67 | 1.70 | 1.32 | 1.70 | 1.32 | 1.81 | 1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 83% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.52% against 1.65%).
- Against the market: long side 0.79% a year (Sharpe 0.81), short side 0.85% (Sharpe 0.61; positive = its names lagged the market); long share 48%. Raw: long 8.66%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.39% | 0.46 | 0.36 |
| mid | 45% | 0.75% | 0.74 | 0.34 |
| high | 31% | 0.51% | 0.58 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | -0.045% | -2.7% | 1383 |
| WLL@2004-01-02 | WLL | -0.043% | -2.6% | 2077 |
| MGNX@2013-10-10 | MGNX | 0.033% | 2.0% | 1662 |
| VVUS@2004-01-02 | VVUS | -0.032% | -1.9% | 627 |
| PBYI@2012-10-19 | PBYI | 0.030% | 1.8% | 1842 |
| SGY@2004-01-02 | SGY | -0.029% | -1.8% | 1027 |
| CWEI@2004-01-02 |  | 0.029% | 1.7% | 1340 |
| AXSM@2015-11-19 | AXSM | 0.029% | 1.7% | 695 |
| TGI@2004-01-02 | TGI | 0.028% | 1.7% | 2517 |
| AVII@2004-01-02 | SRPT | 0.028% | 1.7% | 2327 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00175 | 172.2% | -0.3009% | -1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00133 | 171.6% | 0.2284% | 1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00072 | 295.4% | 0.2114% | 1.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00202 | 77.5% | -0.1564% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1413% | 0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00089 | 146.0% | 0.1304% | 0.8% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00128 | 89.7% | 0.1152% | 0.7% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00153 | 74.6% | 0.1141% | 0.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00119 | 95.9% | 0.1138% | 0.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00118 | 96.0% | 0.1136% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.33 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **27,946**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
