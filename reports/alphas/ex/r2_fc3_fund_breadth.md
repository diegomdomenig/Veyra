# r2_fc3_fund_breadth

Share of the 10 improvement signals (revenue growth, gross and operating margin, NI and CFO change, asset turnover, SG&A ratio, receivables and inventory vs revenue, CFO > NI) that are 1, minus 0.5; at least 6 available; dated t_Q, state (FC3 a).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.58 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -132% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0080 |
| IC information ratio, annualised | 2.33 |
| IC t-stat (Newey-West, 10 lags) | 6.90 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | 0.0084 / 6.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.67 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.54 | 0.45 |
| residual Sharpe after momentum and reversal | 0.38 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.49 |
| rank IC x 100 | 0.80 | 0.89 |
| IC t-stat | 6.90 | 6.77 |
| P&L t-stat, gross, unsmoothed | 1.67 | 1.36 |
| Sharpe, gross, best-net half-life | 0.54 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.17 |
| best-net half-life | 0 | 0 |
| style R² | 0.59 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.38** | 0.38 | 0.01 | 0.58 |
| unsmoothed (h0) | 0.54 | 0.38 | 0.38 | 0.01 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.21 | 0.05 | 0.01 | -0.01 | -0.06 | 0.66 | -0.04 | 0.22 | 0.23 | -0.30 | -0.28 | -0.15 | -0.15 | 0.40 | 0.59 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 0.54 | 0.41% | 0.54% | 4.3% |
| 2 | 0.10 | 0.41 | 0.22% | 0.45% | 3.6% |
| 5 | 0.06 | 0.35 | 0.13% | 0.42% | 3.3% |
| 10 | 0.05 | 0.33 | 0.11% | 0.39% | 3.1% |
| 20 | 0.06 | 0.32 | 0.14% | 0.36% | 2.9% |
| 40 | 0.10 | 0.35 | 0.24% | 0.33% | 2.6% |
| 60 | 0.12 | 0.36 | 0.29% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.80 | 0.75 | 0.72 | 0.71 | 0.70 | 0.69 | 0.68 | 0.68 | 0.66 | 0.66 | 0.66 | 0.65 | 0.65 | 0.63 | 0.62 | 0.62 | 0.62 | 0.62 | 0.60 | 0.59 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.96 | 1.41 | 0.94 | 1.41 | 0.94 | 1.41 | 0.94 |
| 2013 | 0.60 | 0.66 | 0.06 | 0.66 | 0.06 | 0.66 | 0.06 |
| 2014 | 0.75 | 1.48 | 0.83 | 1.48 | 0.83 | 1.48 | 0.83 |
| 2015 | 1.44 | 1.41 | 1.06 | 1.41 | 1.06 | 1.41 | 1.06 |
| 2016 | 0.37 | -1.18 | -1.54 | -1.18 | -1.54 | -1.18 | -1.54 |
| 2017 | 1.78 | 2.98 | 2.59 | 2.98 | 2.59 | 2.98 | 2.59 |
| 2018 | 0.67 | 0.57 | 0.07 | 0.57 | 0.07 | 0.57 | 0.07 |
| 2019 | -0.01 | -0.70 | -1.12 | -0.70 | -1.12 | -0.70 | -1.12 |
| 2020 | 0.30 | -0.72 | -0.93 | -0.72 | -0.93 | -0.72 | -0.93 |
| 2021 | 1.12 | 1.76 | 1.43 | 1.76 | 1.43 | 1.76 | 1.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: -132% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.26% against 1.20%).
- Against the market: long side 0.80% a year (Sharpe 0.50), short side 0.39% (Sharpe 0.33; positive = its names lagged the market); long share 67%. Raw: long 8.67%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.29% | 0.30 | 0.32 |
| mid | 54% | 0.64% | 0.64 | 0.33 |
| high | 23% | 0.27% | 0.24 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.070% | -5.8% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.043% | 3.6% | 985 |
| NVCR@2015-10-02 | NVCR | 0.039% | 3.3% | 1113 |
| DXCM@2005-04-14 | DXCM | 0.033% | 2.8% | 2517 |
| IMGN@2004-01-02 | IMGN | 0.032% | 2.7% | 1340 |
| LE@2014-04-07 | LE | 0.032% | 2.7% | 1701 |
| SM@2004-01-02 | SM | -0.032% | -2.6% | 2307 |
| STRP@2013-08-01 |  | -0.030% | -2.5% | 565 |
| CDE@2004-01-02 | CDE | 0.030% | 2.5% | 1968 |
| TSLA@2010-06-29 | TSLA | 0.029% | 2.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00155 | 172.2% | 0.2671% | 2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 230.9% | 0.1933% | 1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00135 | 134.8% | -0.1819% | -1.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00160 | 103.9% | -0.1658% | -1.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00161 | -92.8% | 0.1489% | 1.2% | yes |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00158 | 88.3% | 0.1397% | 1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00120 | 112.2% | -0.1349% | -1.1% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00174 | 74.6% | 0.1294% | 1.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00134 | 92.7% | -0.1247% | -1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00108 | 112.4% | -0.1217% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.70 | 0.81 | 0.92 |

## Trials

Trials in this window, every evaluation counted: **57,948**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
