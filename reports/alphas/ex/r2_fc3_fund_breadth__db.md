# r2_fc3_fund_breadth__db

Net breadth with a dead band: each line +1 if it improved beyond a fixed band, -1 if it worsened beyond it, 0 in between; mean over available (at least 6).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -134% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0083 |
| IC information ratio, annualised | 2.35 |
| IC t-stat (Newey-West, 10 lags) | 6.99 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | 0.0088 / 6.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.71 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / 0.35% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.45 |
| residual Sharpe after momentum and reversal | 0.39 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.49 |
| rank IC x 100 | 0.83 | 0.91 |
| IC t-stat | 6.99 | 6.84 |
| P&L t-stat, gross, unsmoothed | 1.71 | 1.38 |
| Sharpe, gross, best-net half-life | 0.55 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.18 |
| best-net half-life | 0 | 0 |
| style R² | 0.60 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.39** | 0.39 | 0.01 | 0.59 |
| unsmoothed (h0) | 0.55 | 0.39 | 0.39 | 0.01 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.21 | 0.05 | 0.02 | -0.01 | -0.06 | 0.66 | -0.04 | 0.22 | 0.23 | -0.31 | -0.29 | -0.16 | -0.16 | 0.41 | 0.60 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.21 | 0.55 | 0.47% | 0.54% | 4.3% |
| 2 | 0.13 | 0.43 | 0.30% | 0.45% | 3.6% |
| 5 | 0.08 | 0.37 | 0.19% | 0.42% | 3.3% |
| 10 | 0.07 | 0.34 | 0.16% | 0.39% | 3.1% |
| 20 | 0.09 | 0.35 | 0.21% | 0.36% | 2.9% |
| 40 | 0.15 | 0.39 | 0.36% | 0.33% | 2.6% |
| 60 | 0.16 | 0.40 | 0.39% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.83 | 0.78 | 0.75 | 0.74 | 0.73 | 0.71 | 0.71 | 0.70 | 0.68 | 0.68 | 0.68 | 0.67 | 0.67 | 0.66 | 0.65 | 0.64 | 0.65 | 0.65 | 0.64 | 0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.94 | 1.09 | 0.62 | 1.09 | 0.62 | 1.09 | 0.62 |
| 2013 | 0.67 | 0.74 | 0.16 | 0.74 | 0.16 | 0.74 | 0.16 |
| 2014 | 0.81 | 1.77 | 1.13 | 1.77 | 1.13 | 1.77 | 1.13 |
| 2015 | 1.43 | 1.23 | 0.88 | 1.23 | 0.88 | 1.23 | 0.88 |
| 2016 | 0.35 | -1.21 | -1.55 | -1.21 | -1.55 | -1.21 | -1.55 |
| 2017 | 1.80 | 2.69 | 2.33 | 2.69 | 2.33 | 2.69 | 2.33 |
| 2018 | 0.72 | 0.73 | 0.25 | 0.73 | 0.25 | 0.73 | 0.25 |
| 2019 | 0.03 | -0.44 | -0.86 | -0.44 | -0.86 | -0.44 | -0.86 |
| 2020 | 0.31 | -0.62 | -0.82 | -0.62 | -0.82 | -0.62 | -0.82 |
| 2021 | 1.19 | 1.83 | 1.51 | 1.83 | 1.51 | 1.83 | 1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: -134% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.34% against 1.26%).
- Against the market: long side 0.90% a year (Sharpe 0.55), short side 0.35% (Sharpe 0.29; positive = its names lagged the market); long share 72%. Raw: long 8.77%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.15% | 0.16 | 0.32 |
| mid | 68% | 0.86% | 0.83 | 0.33 |
| high | 20% | 0.25% | 0.22 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.071% | -5.6% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.043% | 3.4% | 985 |
| NVCR@2015-10-02 | NVCR | 0.041% | 3.3% | 1113 |
| DXCM@2005-04-14 | DXCM | 0.037% | 3.0% | 2480 |
| WTW@2004-01-02 | WW | 0.036% | 2.9% | 2411 |
| WLL@2004-01-02 | WLL | 0.035% | 2.7% | 1985 |
| STRP@2013-08-01 |  | -0.034% | -2.7% | 565 |
| SM@2004-01-02 | SM | -0.034% | -2.7% | 2307 |
| FLGT@2016-09-29 | FLGT | 0.033% | 2.6% | 442 |
| IMGN@2004-01-02 | IMGN | 0.032% | 2.5% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00146 | 172.2% | 0.2514% | 2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00146 | 134.8% | -0.1969% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 230.9% | 0.1909% | 1.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00168 | 103.9% | -0.1750% | -1.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00168 | -92.8% | 0.1555% | 1.2% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00126 | 112.2% | -0.1411% | -1.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00158 | 88.3% | 0.1393% | 1.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00146 | 92.7% | -0.1349% | -1.1% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00174 | 74.6% | 0.1301% | 1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00105 | 120.1% | 0.1262% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.69 | 0.87 | 0.93 |

## Trials

Trials in this window, every evaluation counted: **58,396**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
