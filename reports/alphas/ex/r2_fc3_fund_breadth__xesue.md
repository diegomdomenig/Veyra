# r2_fc3_fund_breadth__xesue

The main score minus its cross-sectional fit on the rank of EPS SUE (the headline surprise the market reacts to).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.70 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -69% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 2.06 |
| IC t-stat (Newey-West, 10 lags) | 5.96 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 5.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.94 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 0.30% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.55 |
| residual Sharpe after momentum and reversal | 0.48 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.61 |
| rank IC x 100 | 0.57 | 0.60 |
| IC t-stat | 5.96 | 5.81 |
| P&L t-stat, gross, unsmoothed | 1.94 | 1.67 |
| Sharpe, gross, best-net half-life | 0.46 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.48** | 0.26 | 0.02 | 0.44 |
| unsmoothed (h0) | 0.64 | 0.48 | 0.26 | 0.02 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.09 | 0.04 | -0.02 | -0.01 | 0.57 | -0.07 | 0.33 | 0.14 | -0.32 | -0.28 | -0.20 | -0.18 | 0.50 | 0.52 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.64 | 0.21% | 0.68% | 5.4% |
| 2 | 0.11 | 0.53 | 0.19% | 0.51% | 4.1% |
| 5 | 0.09 | 0.47 | 0.16% | 0.46% | 3.6% |
| 10 | 0.10 | 0.45 | 0.18% | 0.42% | 3.3% |
| 20 | 0.11 | 0.44 | 0.20% | 0.38% | 3.0% |
| 40 | 0.15 | 0.45 | 0.29% | 0.34% | 2.7% |
| 60 | 0.17 | 0.46 | 0.34% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.54 | 0.51 | 0.51 | 0.51 | 0.49 | 0.48 | 0.48 | 0.48 | 0.48 | 0.48 | 0.47 | 0.47 | 0.46 | 0.45 | 0.44 | 0.45 | 0.44 | 0.43 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.71 | 1.55 | 0.92 | 1.55 | 0.92 | 0.89 | 0.52 |
| 2013 | 0.26 | 0.30 | -0.53 | 0.30 | -0.53 | 0.12 | -0.32 |
| 2014 | 0.58 | 1.79 | 0.99 | 1.79 | 0.99 | 1.40 | 0.96 |
| 2015 | 0.85 | 1.09 | 0.53 | 1.09 | 0.53 | 1.11 | 0.79 |
| 2016 | 0.08 | -1.71 | -2.20 | -1.71 | -2.20 | -1.58 | -1.84 |
| 2017 | 1.42 | 3.22 | 2.68 | 3.22 | 2.68 | 2.58 | 2.32 |
| 2018 | 0.66 | 1.08 | 0.44 | 1.08 | 0.44 | 0.86 | 0.53 |
| 2019 | 0.09 | 0.05 | -0.54 | 0.05 | -0.54 | -1.17 | -1.51 |
| 2020 | 0.33 | -0.44 | -0.79 | -0.44 | -0.79 | -0.36 | -0.58 |
| 2021 | 0.70 | 1.28 | 0.81 | 1.28 | 0.81 | 1.54 | 1.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: -69% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.23% against 1.14%).
- Against the market: long side 0.73% a year (Sharpe 0.53), short side 0.39% (Sharpe 0.39; positive = its names lagged the market); long share 65%. Raw: long 8.61%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.25% | 0.29 | 0.32 |
| mid | 51% | 0.58% | 0.63 | 0.33 |
| high | 27% | 0.31% | 0.35 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.080% | -7.0% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.054% | 4.8% | 985 |
| FLGT@2016-09-29 | FLGT | 0.032% | 2.8% | 442 |
| DXCM@2005-04-14 | DXCM | 0.032% | 2.8% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.031% | 2.7% | 989 |
| SM@2004-01-02 | SM | -0.031% | -2.7% | 2307 |
| SGMO@2004-01-02 | SGMO | 0.030% | 2.6% | 1890 |
| NVCR@2015-10-02 | NVCR | 0.029% | 2.6% | 1113 |
| FIZ@2004-01-02 | FIZZ | 0.029% | 2.6% | 1471 |
| REGN@2004-01-02 | REGN | -0.029% | -2.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00151 | 172.2% | 0.2606% | 2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00153 | 134.8% | -0.2068% | -1.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00179 | 103.9% | -0.1860% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00067 | 230.9% | 0.1548% | 1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00153 | 92.7% | -0.1414% | -1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00123 | 112.4% | -0.1387% | -1.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00147 | -92.8% | 0.1360% | 1.2% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00109 | 120.1% | 0.1310% | 1.2% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00140 | 92.8% | -0.1302% | -1.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00125 | 95.1% | -0.1193% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.57 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **20,806**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
