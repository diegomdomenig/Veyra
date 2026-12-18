# r2_fc3_fund_breadth__nohead

Breadth over the eight non-headline signals (margins, cash flow, turnover, SG&A, receivables, inventory, CFO > NI; revenue growth and NI change left out; at least 5).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -97% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0070 |
| IC information ratio, annualised | 2.29 |
| IC t-stat (Newey-West, 10 lags) | 6.82 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | 0.0075 / 6.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.51 |
| residual Sharpe after momentum and reversal | 0.46 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.56 |
| rank IC x 100 | 0.70 | 0.78 |
| IC t-stat | 6.82 | 6.77 |
| P&L t-stat, gross, unsmoothed | 1.80 | 1.56 |
| Sharpe, gross, best-net half-life | 0.47 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.18 |
| best-net half-life | 60 | 0 |
| style R² | 0.52 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.46** | 0.32 | -0.01 | 0.51 |
| unsmoothed (h0) | 0.58 | 0.46 | 0.32 | -0.01 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.18 | 0.04 | 0.05 | -0.03 | -0.05 | 0.61 | -0.01 | 0.24 | 0.18 | -0.28 | -0.27 | -0.14 | -0.15 | 0.43 | 0.52 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.58 | 0.38% | 0.55% | 4.3% |
| 2 | 0.09 | 0.44 | 0.19% | 0.46% | 3.6% |
| 5 | 0.06 | 0.39 | 0.12% | 0.43% | 3.4% |
| 10 | 0.06 | 0.37 | 0.13% | 0.40% | 3.2% |
| 20 | 0.09 | 0.39 | 0.20% | 0.37% | 2.9% |
| 40 | 0.18 | 0.45 | 0.39% | 0.33% | 2.6% |
| 60 | 0.21 | 0.47 | 0.45% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.70 | 0.65 | 0.62 | 0.62 | 0.61 | 0.60 | 0.59 | 0.59 | 0.58 | 0.57 | 0.58 | 0.57 | 0.57 | 0.56 | 0.55 | 0.54 | 0.54 | 0.54 | 0.52 | 0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.94 | 1.85 | 1.34 | 1.85 | 1.34 | 1.53 | 1.18 |
| 2013 | 0.59 | 0.96 | 0.33 | 0.96 | 0.33 | 0.27 | -0.12 |
| 2014 | 0.68 | 1.81 | 1.15 | 1.81 | 1.15 | 2.19 | 1.76 |
| 2015 | 1.04 | 0.81 | 0.38 | 0.81 | 0.38 | 0.55 | 0.25 |
| 2016 | 0.46 | -0.95 | -1.37 | -0.95 | -1.37 | -0.83 | -1.08 |
| 2017 | 1.55 | 2.62 | 2.21 | 2.62 | 2.21 | 1.96 | 1.73 |
| 2018 | 0.69 | 0.91 | 0.42 | 0.91 | 0.42 | 0.50 | 0.20 |
| 2019 | -0.17 | -0.59 | -1.07 | -0.59 | -1.07 | -1.47 | -1.80 |
| 2020 | 0.14 | -1.04 | -1.27 | -1.04 | -1.27 | -0.80 | -0.99 |
| 2021 | 1.12 | 2.07 | 1.71 | 2.07 | 1.71 | 2.16 | 1.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: -97% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.24% against 1.18%).
- Against the market: long side 1.03% a year (Sharpe 0.65), short side 0.14% (Sharpe 0.12; positive = its names lagged the market); long share 88%. Raw: long 8.90%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.22% | 0.23 | 0.32 |
| mid | 63% | 0.74% | 0.78 | 0.33 |
| high | 18% | 0.22% | 0.22 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.082% | -7.0% | 2285 |
| NVCR@2015-10-02 | NVCR | 0.041% | 3.5% | 1113 |
| DXCM@2005-04-14 | DXCM | 0.038% | 3.2% | 2517 |
| IMGN@2004-01-02 | IMGN | 0.036% | 3.1% | 1298 |
| CDE@2004-01-02 | CDE | 0.035% | 3.0% | 1968 |
| TSLA@2010-06-29 | TSLA | 0.035% | 2.9% | 2517 |
| TNDM@2013-11-14 | TNDM | 0.032% | 2.7% | 903 |
| SGMO@2004-01-02 | SGMO | 0.032% | 2.7% | 1890 |
| STRP@2013-08-01 |  | -0.031% | -2.6% | 565 |
| TRIP@2011-12-21 | TRIP | -0.030% | -2.5% | 2234 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00170 | 172.2% | 0.2935% | 2.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00167 | 134.8% | -0.2245% | -1.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00187 | 103.9% | -0.1942% | -1.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00172 | -92.8% | 0.1592% | 1.4% | yes |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00166 | 92.7% | -0.1540% | -1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00121 | 112.2% | -0.1361% | -1.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00154 | 88.3% | 0.1358% | 1.2% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00128 | 92.8% | -0.1190% | -1.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00170 | 67.9% | -0.1155% | -1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00101 | 112.4% | -0.1134% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.75 | 0.79 |

## Trials

Trials in this window, every evaluation counted: **59,488**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
