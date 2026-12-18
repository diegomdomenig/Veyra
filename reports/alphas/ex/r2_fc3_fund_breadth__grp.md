# r2_fc3_fund_breadth__grp

Breadth by group: the mean of the group shares for growth, margins, earnings/cash and efficiency (correlated lines count once), minus 0.5.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.29 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -134% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0081 |
| IC information ratio, annualised | 2.19 |
| IC t-stat (Newey-West, 10 lags) | 6.51 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 6% |
| event IC (scored names only), mean / t-stat | 0.0084 / 6.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.45% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.49 | 0.39 |
| residual Sharpe after momentum and reversal | 0.29 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.42 |
| rank IC x 100 | 0.81 | 0.90 |
| IC t-stat | 6.51 | 6.35 |
| P&L t-stat, gross, unsmoothed | 1.51 | 1.18 |
| Sharpe, gross, best-net half-life | 0.49 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.13 |
| best-net half-life | 0 | 0 |
| style R² | 0.63 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.49 | **0.29** | 0.41 | 0.01 | 0.61 |
| unsmoothed (h0) | 0.49 | 0.29 | 0.41 | 0.01 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.20 | 0.08 | 0.02 | -0.01 | -0.03 | 0.68 | -0.04 | 0.28 | 0.21 | -0.34 | -0.32 | -0.20 | -0.20 | 0.45 | 0.63 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.49 | 0.39% | 0.52% | 4.2% |
| 2 | 0.10 | 0.38 | 0.24% | 0.44% | 3.5% |
| 5 | 0.07 | 0.34 | 0.16% | 0.41% | 3.2% |
| 10 | 0.06 | 0.32 | 0.15% | 0.38% | 3.0% |
| 20 | 0.07 | 0.31 | 0.17% | 0.35% | 2.8% |
| 40 | 0.11 | 0.34 | 0.27% | 0.32% | 2.6% |
| 60 | 0.13 | 0.36 | 0.33% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.81 | 0.77 | 0.74 | 0.73 | 0.72 | 0.71 | 0.70 | 0.70 | 0.69 | 0.68 | 0.68 | 0.67 | 0.66 | 0.65 | 0.64 | 0.64 | 0.65 | 0.65 | 0.63 | 0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.88 | 1.12 | 0.68 | 1.12 | 0.68 | 1.12 | 0.68 |
| 2013 | 0.59 | 0.52 | -0.03 | 0.52 | -0.03 | 0.52 | -0.03 |
| 2014 | 0.69 | 1.41 | 0.78 | 1.41 | 0.78 | 1.41 | 0.78 |
| 2015 | 1.54 | 1.37 | 1.05 | 1.37 | 1.05 | 1.37 | 1.05 |
| 2016 | 0.12 | -1.69 | -2.00 | -1.69 | -2.00 | -1.69 | -2.00 |
| 2017 | 1.86 | 3.18 | 2.82 | 3.18 | 2.82 | 3.18 | 2.82 |
| 2018 | 0.66 | 0.52 | 0.02 | 0.52 | 0.02 | 0.52 | 0.02 |
| 2019 | 0.12 | -0.49 | -0.87 | -0.49 | -0.87 | -0.49 | -0.87 |
| 2020 | 0.54 | -0.35 | -0.55 | -0.35 | -0.55 | -0.35 | -0.55 |
| 2021 | 1.07 | 1.46 | 1.14 | 1.46 | 1.14 | 1.46 | 1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.49

- Top 1% of name-days: -134% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.23% against 1.17%).
- Against the market: long side 0.70% a year (Sharpe 0.42), short side 0.45% (Sharpe 0.37; positive = its names lagged the market); long share 61%. Raw: long 8.58%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.24% | 0.24 | 0.33 |
| mid | 60% | 0.70% | 0.66 | 0.33 |
| high | 19% | 0.23% | 0.20 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.075% | -6.4% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.041% | 3.5% | 985 |
| NVCR@2015-10-02 | NVCR | 0.038% | 3.3% | 1113 |
| LE@2014-04-07 | LE | 0.038% | 3.2% | 1701 |
| IMGN@2004-01-02 | IMGN | 0.034% | 2.9% | 1340 |
| DXCM@2005-04-14 | DXCM | 0.032% | 2.8% | 2517 |
| SM@2004-01-02 | SM | -0.032% | -2.7% | 2307 |
| SGMO@2004-01-02 | SGMO | 0.032% | 2.7% | 1890 |
| BCRX@2004-01-02 | BCRX | -0.031% | -2.6% | 987 |
| GTN@2004-01-02 | GTN | 0.030% | 2.6% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00153 | 172.2% | 0.2638% | 2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00110 | 230.9% | 0.2540% | 2.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00138 | 134.8% | -0.1860% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00164 | 103.9% | -0.1709% | -1.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00167 | -92.8% | 0.1549% | 1.3% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00128 | 112.2% | -0.1439% | -1.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00157 | 88.3% | 0.1388% | 1.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00137 | 95.1% | -0.1305% | -1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00114 | 112.4% | -0.1278% | -1.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00138 | 92.7% | -0.1275% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.72 | 0.82 | 0.93 |

## Trials

Trials in this window, every evaluation counted: **58,550**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
