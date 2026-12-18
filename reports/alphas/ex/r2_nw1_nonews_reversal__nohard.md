# r2_nw1_nonews_reversal__nohard

As main with 'news' meaning a non-LIST CORP (hard corporate event) article: moves on soft, analyst or list-only days count as no-news.

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.34 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.88 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 14% / -4% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.24 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.81 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -1.87 |
| annual return, net of 5 bps | -1.18% |
| daily turnover | 26.1% |
| cost-model cost a year | 9.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.40% / 0.97% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.65 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.49 | 0.19 |
| residual Sharpe after momentum and reversal | 0.34 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.69 |
| rank IC x 100 | -0.03 | 0.03 |
| IC t-stat | -0.24 | 0.18 |
| P&L t-stat, gross, unsmoothed | 1.37 | 0.61 |
| Sharpe, gross, best-net half-life | 0.60 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.18 |
| best-net half-life | 20 | 20 |
| style R² | 0.65 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.85 | **0.34** | -0.01 | 0.91 | 0.84 |
| unsmoothed (h0) | 0.49 | -0.05 | 0.03 | 0.55 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.34 | 0.01 | -0.10 | 0.07 | 0.24 | -0.38 | -0.61 | -0.12 | -0.30 | 0.20 | 0.30 | 0.23 | 0.21 | -0.06 | 0.65 | -1.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.51 | 0.49 | -17.34% | 18.62% | 147.8% |
| 2 | -1.81 | 0.85 | -6.68% | 9.56% | 75.9% |
| 5 | -0.86 | 0.84 | -3.29% | 6.29% | 49.9% |
| 10 | -0.45 | 0.79 | -1.74% | 4.54% | 36.0% |
| 20 | -0.30 | 0.60 | -1.18% | 3.29% | 26.1% |
| 40 | -0.31 | 0.33 | -1.30% | 2.44% | 19.4% |
| 60 | -0.36 | 0.18 | -1.55% | 2.09% | 16.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.05 | 0.17 | -0.20 | -0.11 | 0.03 | -0.02 | 0.02 | -0.21 | -0.12 | 0.08 | 0.09 | 0.13 | -0.17 | -0.09 | 0.05 | 0.07 | 0.02 | -0.07 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 2.54 | -2.89 | 2.27 | -8.12 | 2.02 | 0.61 |
| 2013 | -0.02 | 2.08 | -4.28 | 1.26 | -11.46 | 0.65 | -1.14 |
| 2014 | -0.59 | -0.75 | -4.62 | -2.05 | -11.15 | -0.69 | -1.74 |
| 2015 | 0.27 | 0.95 | -2.75 | 0.93 | -6.70 | -0.67 | -1.59 |
| 2016 | -0.18 | -0.24 | -3.99 | 0.49 | -6.91 | 0.95 | -0.36 |
| 2017 | 0.01 | 1.01 | -3.73 | 0.60 | -9.32 | 1.01 | -0.40 |
| 2018 | 0.40 | 1.71 | -2.73 | 2.11 | -6.79 | 0.08 | -1.20 |
| 2019 | -0.73 | -0.99 | -5.01 | -1.89 | -10.45 | 1.30 | 0.04 |
| 2020 | 0.29 | 2.02 | 0.86 | 1.19 | -1.63 | 1.04 | 0.62 |
| 2021 | -0.23 | 0.59 | -1.54 | 0.15 | -4.27 | 0.96 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.85

- Top 1% of name-days: 54% of the gross P&L (14% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 3.17% against 3.13%).
- Against the market: long side 1.60% a year (Sharpe 0.78), short side 1.53% (Sharpe 0.84; positive = its names lagged the market); long share 51%. Raw: long 9.47%, short -6.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.61% | 0.41 | 0.35 |
| mid | 43% | 1.35% | 0.86 | 0.34 |
| high | 37% | 1.17% | 0.85 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.038% | -1.2% | 1340 |
| CHRS@2014-11-06 | CHRS | 0.034% | 1.1% | 1491 |
| MXWL@2004-01-02 | MXWL | -0.033% | -1.0% | 901 |
| CLVS@2011-11-16 | CLVS | 0.032% | 1.0% | 1913 |
| BZH@2004-01-02 | BZH | 0.032% | 1.0% | 2307 |
| ARVN@2018-09-27 | ARVN | -0.032% | -1.0% | 525 |
| BTE@2006-03-27 | BTE | -0.032% | -1.0% | 984 |
| XONE@2013-02-07 |  | -0.031% | -1.0% | 1195 |
| HA@2004-01-02 | HA | -0.030% | -1.0% | 2370 |
| AVII@2004-01-02 | SRPT | -0.030% | -0.9% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00093 | 281.1% | -0.2627% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00134 | 145.0% | 0.1941% | 0.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00173 | 110.5% | 0.1915% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00184 | 95.1% | -0.1753% | -0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00083 | 199.7% | -0.1664% | -0.5% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | -0.00570 | -29.0% | 0.1651% | 0.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00194 | 84.4% | 0.1638% | 0.5% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00278 | -57.8% | 0.1607% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00054 | 295.4% | 0.1596% | 0.5% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.00299 | 53.2% | -0.1590% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: 25% of the gross P&L (14% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.53% against 1.53%).
- Against the market: long side 0.80% a year (Sharpe 0.47), short side 0.73% (Sharpe 0.44; positive = its names lagged the market); long share 52%. Raw: long 8.69%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.55% | 0.40 | 0.36 |
| mid | 34% | 0.52% | 0.35 | 0.34 |
| high | 30% | 0.46% | 0.38 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.047% | -3.1% | 1676 |
| WATT@2014-03-28 | WATT | 0.039% | 2.6% | 598 |
| THC@2004-01-02 | THC | 0.034% | 2.2% | 2086 |
| BAS@2005-12-09 | BAS | 0.034% | 2.2% | 1261 |
| CHRS@2014-11-06 | CHRS | 0.032% | 2.1% | 1314 |
| SAH@2004-01-02 | SAH | 0.031% | 2.0% | 2321 |
| MBI@2004-01-02 | MBI | -0.031% | -2.0% | 2286 |
| VPRT@2005-09-30 | CMPR | 0.031% | 2.0% | 2360 |
| OSTK@2004-01-02 | OSTK | -0.030% | -2.0% | 1845 |
| ZAGG@2009-11-10 | ZAGG | 0.030% | 2.0% | 970 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00130 | 281.1% | -0.3656% | -2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00152 | 193.5% | 0.2944% | 1.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00174 | 168.1% | 0.2929% | 1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00126 | 230.9% | -0.2908% | -1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00115 | 171.6% | 0.1981% | 1.3% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00347 | 52.9% | 0.1837% | 1.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00156 | 110.5% | 0.1729% | 1.1% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00212 | 69.6% | -0.1474% | -1.0% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00164 | 84.4% | 0.1387% | 0.9% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00238 | -57.8% | 0.1377% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.01 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **15,164**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
