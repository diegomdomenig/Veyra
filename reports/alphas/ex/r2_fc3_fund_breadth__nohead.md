# r2_fc3_fund_breadth__nohead

Breadth over the eight non-headline signals (margins, cash flow, turnover, SG&A, receivables, inventory, CFO > NI; revenue growth and NI change left out; at least 5).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -97% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0070 |
| IC information ratio, annualised | 2.28 |
| IC t-stat (Newey-West, 10 lags) | 6.77 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | 0.0075 / 6.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / 0.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.51 |
| residual Sharpe after momentum and reversal | 0.45 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.55 |
| rank IC x 100 | 0.70 | 0.77 |
| IC t-stat | 6.77 | 6.73 |
| P&L t-stat, gross, unsmoothed | 1.78 | 1.54 |
| Sharpe, gross, best-net half-life | 0.46 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.18 |
| best-net half-life | 60 | 0 |
| style R² | 0.52 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.45** | 0.32 | -0.01 | 0.50 |
| unsmoothed (h0) | 0.58 | 0.45 | 0.32 | -0.01 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.18 | 0.04 | 0.05 | -0.03 | -0.05 | 0.61 | -0.01 | 0.24 | 0.18 | -0.28 | -0.27 | -0.14 | -0.15 | 0.43 | 0.52 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 0.58 | 0.37% | 0.55% | 4.3% |
| 2 | 0.08 | 0.43 | 0.17% | 0.46% | 3.6% |
| 5 | 0.05 | 0.38 | 0.11% | 0.43% | 3.4% |
| 10 | 0.06 | 0.37 | 0.13% | 0.40% | 3.2% |
| 20 | 0.09 | 0.38 | 0.19% | 0.37% | 2.9% |
| 40 | 0.17 | 0.45 | 0.37% | 0.33% | 2.6% |
| 60 | 0.20 | 0.46 | 0.43% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.70 | 0.64 | 0.62 | 0.61 | 0.60 | 0.59 | 0.58 | 0.58 | 0.57 | 0.57 | 0.57 | 0.56 | 0.56 | 0.55 | 0.54 | 0.53 | 0.53 | 0.53 | 0.52 | 0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.93 | 1.82 | 1.30 | 1.82 | 1.30 | 1.46 | 1.11 |
| 2013 | 0.57 | 0.97 | 0.35 | 0.97 | 0.35 | 0.25 | -0.15 |
| 2014 | 0.67 | 1.83 | 1.16 | 1.83 | 1.16 | 2.23 | 1.80 |
| 2015 | 1.04 | 0.80 | 0.38 | 0.80 | 0.38 | 0.50 | 0.21 |
| 2016 | 0.46 | -0.94 | -1.36 | -0.94 | -1.36 | -0.80 | -1.06 |
| 2017 | 1.55 | 2.60 | 2.19 | 2.60 | 2.19 | 1.95 | 1.71 |
| 2018 | 0.69 | 0.91 | 0.42 | 0.91 | 0.42 | 0.49 | 0.19 |
| 2019 | -0.17 | -0.56 | -1.04 | -0.56 | -1.04 | -1.45 | -1.78 |
| 2020 | 0.12 | -1.06 | -1.30 | -1.06 | -1.30 | -0.78 | -0.97 |
| 2021 | 1.12 | 2.02 | 1.66 | 2.02 | 1.66 | 2.13 | 1.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: -97% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.23% against 1.16%).
- Against the market: long side 1.02% a year (Sharpe 0.64), short side 0.13% (Sharpe 0.11; positive = its names lagged the market); long share 89%. Raw: long 8.89%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.21% | 0.22 | 0.32 |
| mid | 62% | 0.72% | 0.76 | 0.32 |
| high | 20% | 0.23% | 0.24 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.082% | -7.1% | 2285 |
| NVCR@2015-10-02 | NVCR | 0.041% | 3.6% | 1113 |
| DXCM@2005-04-14 | DXCM | 0.038% | 3.2% | 2517 |
| IMGN@2004-01-02 | IMGN | 0.036% | 3.1% | 1298 |
| TSLA@2010-06-29 | TSLA | 0.035% | 3.0% | 2517 |
| CDE@2004-01-02 | CDE | 0.035% | 3.0% | 1968 |
| TNDM@2013-11-14 | TNDM | 0.032% | 2.8% | 903 |
| SGMO@2004-01-02 | SGMO | 0.032% | 2.7% | 1890 |
| STRP@2013-08-01 |  | -0.031% | -2.6% | 565 |
| TRIP@2011-12-21 | TRIP | -0.030% | -2.6% | 2234 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00170 | 172.2% | 0.2934% | 2.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00166 | 134.8% | -0.2245% | -1.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00186 | 103.9% | -0.1937% | -1.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00171 | -92.8% | 0.1590% | 1.4% | yes |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00166 | 92.7% | -0.1539% | -1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00121 | 112.2% | -0.1362% | -1.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00154 | 88.3% | 0.1357% | 1.2% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00129 | 92.8% | -0.1192% | -1.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00170 | 67.9% | -0.1154% | -1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00100 | 112.4% | -0.1128% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.74 | 0.79 |

## Trials

Trials in this window, every evaluation counted: **20,890**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
