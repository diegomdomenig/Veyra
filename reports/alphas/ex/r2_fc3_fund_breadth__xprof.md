# r2_fc3_fund_breadth__xprof

The main score minus its cross-sectional fit on the rank of the profitability level (NI ttm / assets): breadth beyond being profitable.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.29 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -137% / 12% / 11% |
| rank IC (1 session ahead), mean | 0.0075 |
| IC information ratio, annualised | 2.21 |
| IC t-stat (Newey-West, 10 lags) | 6.56 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0075 / 6.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.52 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.49 | 0.46 |
| residual Sharpe after momentum and reversal | 0.29 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.49 |
| rank IC x 100 | 0.75 | 0.82 |
| IC t-stat | 6.56 | 6.47 |
| P&L t-stat, gross, unsmoothed | 1.52 | 1.41 |
| Sharpe, gross, best-net half-life | 0.49 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.16 |
| best-net half-life | 0 | 0 |
| style R² | 0.60 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.49 | **0.29** | 0.38 | 0.01 | 0.59 |
| unsmoothed (h0) | 0.49 | 0.29 | 0.38 | 0.01 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.20 | 0.09 | 0.00 | -0.02 | -0.04 | 0.67 | -0.05 | 0.23 | 0.21 | -0.31 | -0.29 | -0.19 | -0.16 | 0.42 | 0.60 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.49 | 0.28% | 0.54% | 4.3% |
| 2 | 0.05 | 0.36 | 0.10% | 0.45% | 3.6% |
| 5 | 0.01 | 0.31 | 0.02% | 0.42% | 3.3% |
| 10 | 0.00 | 0.29 | 0.01% | 0.39% | 3.1% |
| 20 | 0.01 | 0.28 | 0.03% | 0.36% | 2.8% |
| 40 | 0.05 | 0.30 | 0.12% | 0.33% | 2.6% |
| 60 | 0.07 | 0.31 | 0.16% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.75 | 0.70 | 0.67 | 0.67 | 0.66 | 0.64 | 0.63 | 0.63 | 0.62 | 0.62 | 0.62 | 0.61 | 0.60 | 0.59 | 0.58 | 0.57 | 0.58 | 0.58 | 0.56 | 0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.93 | 1.47 | 1.00 | 1.47 | 1.00 | 1.47 | 1.00 |
| 2013 | 0.59 | 0.78 | 0.18 | 0.78 | 0.18 | 0.78 | 0.18 |
| 2014 | 0.73 | 1.52 | 0.87 | 1.52 | 0.87 | 1.52 | 0.87 |
| 2015 | 1.39 | 1.32 | 0.96 | 1.32 | 0.96 | 1.32 | 0.96 |
| 2016 | 0.32 | -1.29 | -1.64 | -1.29 | -1.64 | -1.29 | -1.64 |
| 2017 | 1.72 | 2.87 | 2.46 | 2.87 | 2.46 | 2.87 | 2.46 |
| 2018 | 0.64 | 0.52 | 0.02 | 0.52 | 0.02 | 0.52 | 0.02 |
| 2019 | -0.01 | -0.67 | -1.10 | -0.67 | -1.10 | -0.67 | -1.10 |
| 2020 | 0.31 | -0.63 | -0.85 | -0.63 | -0.85 | -0.63 | -0.85 |
| 2021 | 0.87 | 1.35 | 1.00 | 1.35 | 1.00 | 1.35 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.49

- Top 1% of name-days: -137% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.14% against 1.08%).
- Against the market: long side 0.71% a year (Sharpe 0.45), short side 0.36% (Sharpe 0.31; positive = its names lagged the market); long share 66%. Raw: long 8.58%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.19% | 0.19 | 0.33 |
| mid | 56% | 0.61% | 0.61 | 0.33 |
| high | 26% | 0.28% | 0.26 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.062% | -5.7% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.044% | 4.1% | 985 |
| NVCR@2015-10-02 | NVCR | 0.039% | 3.6% | 1113 |
| DXCM@2005-04-14 | DXCM | 0.035% | 3.3% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.033% | 3.1% | 2517 |
| IMGN@2004-01-02 | IMGN | 0.032% | 3.0% | 1340 |
| STRP@2013-08-01 |  | -0.031% | -2.9% | 565 |
| SM@2004-01-02 | SM | -0.030% | -2.8% | 2307 |
| LE@2014-04-07 | LE | 0.030% | 2.8% | 1701 |
| SGMO@2004-01-02 | SGMO | 0.030% | 2.7% | 1890 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00160 | 172.2% | 0.2754% | 2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 230.9% | 0.1933% | 1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00125 | 134.8% | -0.1682% | -1.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00161 | -92.8% | 0.1492% | 1.4% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00143 | 103.9% | -0.1488% | -1.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00160 | 88.3% | 0.1416% | 1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00119 | 112.2% | -0.1334% | -1.2% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00176 | 74.6% | 0.1310% | 1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00108 | 120.1% | 0.1298% | 1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00108 | 112.4% | -0.1209% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.77 | 0.86 |

## Trials

Trials in this window, every evaluation counted: **60,510**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
