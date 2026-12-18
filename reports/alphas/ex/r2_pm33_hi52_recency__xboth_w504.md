# r2_pm33_hi52_recency__xboth_w504

Recency of the 504-session high with its nearness and plain 12-1 momentum regressed out.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.58 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.74 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 90% / 13% / -6% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.32 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.31 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 0.70% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.68 |
| residual Sharpe after momentum and reversal | 0.58 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.65 |
| rank IC x 100 | 0.20 | 0.26 |
| IC t-stat | 2.32 | 2.51 |
| P&L t-stat, gross, unsmoothed | 2.31 | 1.99 |
| Sharpe, gross, best-net half-life | 0.70 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.32 |
| best-net half-life | 5 | 5 |
| style R² | 0.28 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.58** | 0.05 | 0.08 | 0.06 |
| unsmoothed (h0) | 0.76 | 0.58 | 0.05 | 0.08 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.19 | 0.19 | -0.01 | -0.04 | 0.14 | 0.13 | -0.12 | 0.46 | -0.19 | -0.17 | -0.10 | -0.15 | -0.15 | 0.20 | 0.28 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.76 | 0.20% | 0.75% | 6.0% |
| 2 | 0.28 | 0.75 | 0.44% | 0.47% | 3.7% |
| 5 | 0.29 | 0.70 | 0.44% | 0.39% | 3.1% |
| 10 | 0.24 | 0.64 | 0.38% | 0.35% | 2.8% |
| 20 | 0.16 | 0.53 | 0.25% | 0.32% | 2.6% |
| 40 | 0.11 | 0.46 | 0.17% | 0.30% | 2.4% |
| 60 | 0.11 | 0.45 | 0.17% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.20 | 0.20 | 0.20 | 0.19 | 0.19 | 0.19 | 0.19 | 0.18 | 0.20 | 0.20 | 0.20 | 0.20 | 0.19 | 0.20 | 0.20 | 0.20 | 0.19 | 0.18 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | -0.13 | -0.97 | -0.13 | -0.97 | -0.28 | -0.82 |
| 2013 | -0.07 | -0.40 | -1.34 | -0.40 | -1.34 | -0.22 | -0.79 |
| 2014 | 0.01 | 0.37 | -0.45 | 0.37 | -0.45 | 0.59 | 0.11 |
| 2015 | 0.47 | 0.70 | 0.07 | 0.70 | 0.07 | 0.49 | 0.07 |
| 2016 | -0.37 | -0.53 | -0.99 | -0.53 | -0.99 | -0.55 | -0.87 |
| 2017 | 0.65 | 2.53 | 1.72 | 2.53 | 1.72 | 2.45 | 1.92 |
| 2018 | 0.07 | -0.15 | -0.82 | -0.15 | -0.82 | -0.15 | -0.55 |
| 2019 | 0.22 | -0.13 | -0.67 | -0.13 | -0.67 | -0.14 | -0.51 |
| 2020 | 0.42 | 2.67 | 2.14 | 2.67 | 2.14 | 2.51 | 2.12 |
| 2021 | 0.57 | 2.02 | 1.44 | 2.02 | 1.44 | 1.97 | 1.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: 90% of the gross P&L (13% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.13% against 1.20%).
- Against the market: long side 0.40% a year (Sharpe 0.41), short side 0.79% (Sharpe 0.63; positive = its names lagged the market); long share 34%. Raw: long 8.28%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.46% | 0.53 | 0.37 |
| mid | 39% | 0.47% | 0.53 | 0.33 |
| high | 22% | 0.27% | 0.36 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.047% | 4.0% | 1842 |
| BAS@2005-12-09 | BAS | -0.043% | -3.6% | 1383 |
| WLL@2004-01-02 | WLL | -0.041% | -3.4% | 2077 |
| VVUS@2004-01-02 | VVUS | -0.032% | -2.6% | 627 |
| MGNX@2013-10-10 | MGNX | 0.031% | 2.6% | 1662 |
| BTE@2006-03-27 | BTE | -0.030% | -2.5% | 984 |
| SGY@2004-01-02 | SGY | -0.029% | -2.4% | 1027 |
| TGI@2004-01-02 | TGI | 0.029% | 2.4% | 2517 |
| CWEI@2004-01-02 |  | 0.028% | 2.3% | 1340 |
| BCEI@2011-12-15 |  | -0.027% | -2.3% | 1408 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00104 | 295.4% | 0.3073% | 2.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00178 | 172.2% | -0.3060% | -2.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00136 | 171.6% | 0.2328% | 1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00144 | 145.0% | -0.2093% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00067 | 230.9% | 0.1538% | 1.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00197 | 77.5% | -0.1531% | -1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00093 | 146.0% | 0.1365% | 1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00093 | 140.1% | -0.1304% | -1.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00135 | 95.1% | 0.1280% | 1.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00141 | 89.7% | 0.1269% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.18 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **28,786**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
