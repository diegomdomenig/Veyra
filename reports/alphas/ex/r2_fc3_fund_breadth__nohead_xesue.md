# r2_fc3_fund_breadth__nohead_xesue

__nohead minus its cross-sectional fit on the rank of EPS SUE.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -57% / 11% / 7% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 2.03 |
| IC t-stat (Newey-West, 10 lags) | 5.95 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0051 / 5.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.61 |
| residual Sharpe after momentum and reversal | 0.54 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.66 |
| rank IC x 100 | 0.51 | 0.54 |
| IC t-stat | 5.95 | 5.91 |
| P&L t-stat, gross, unsmoothed | 2.01 | 1.85 |
| Sharpe, gross, best-net half-life | 0.54 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.54** | 0.22 | 0.00 | 0.37 |
| unsmoothed (h0) | 0.66 | 0.54 | 0.22 | 0.00 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.06 | 0.05 | -0.03 | -0.04 | 0.53 | -0.02 | 0.21 | 0.15 | -0.27 | -0.24 | -0.18 | -0.12 | 0.41 | 0.42 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.66 | 0.19% | 0.64% | 5.1% |
| 2 | 0.07 | 0.52 | 0.13% | 0.50% | 4.0% |
| 5 | 0.05 | 0.47 | 0.09% | 0.45% | 3.6% |
| 10 | 0.07 | 0.46 | 0.12% | 0.42% | 3.3% |
| 20 | 0.10 | 0.47 | 0.18% | 0.38% | 3.0% |
| 40 | 0.19 | 0.52 | 0.34% | 0.34% | 2.7% |
| 60 | 0.22 | 0.54 | 0.39% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.48 | 0.45 | 0.45 | 0.45 | 0.43 | 0.43 | 0.42 | 0.42 | 0.42 | 0.42 | 0.41 | 0.42 | 0.41 | 0.40 | 0.39 | 0.39 | 0.39 | 0.38 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.74 | 1.95 | 1.32 | 1.95 | 1.32 | 1.66 | 1.27 |
| 2013 | 0.35 | 0.75 | -0.05 | 0.75 | -0.05 | 0.31 | -0.13 |
| 2014 | 0.52 | 1.74 | 0.96 | 1.74 | 0.96 | 2.02 | 1.55 |
| 2015 | 0.56 | 0.35 | -0.25 | 0.35 | -0.25 | 0.14 | -0.23 |
| 2016 | 0.21 | -1.36 | -1.91 | -1.36 | -1.91 | -0.84 | -1.14 |
| 2017 | 1.26 | 2.70 | 2.17 | 2.70 | 2.17 | 2.27 | 2.00 |
| 2018 | 0.69 | 1.28 | 0.70 | 1.28 | 0.70 | 0.78 | 0.45 |
| 2019 | -0.12 | -0.06 | -0.68 | -0.06 | -0.68 | -1.30 | -1.67 |
| 2020 | 0.13 | -0.96 | -1.33 | -0.96 | -1.33 | -0.90 | -1.15 |
| 2021 | 0.79 | 1.85 | 1.36 | 1.85 | 1.36 | 2.11 | 1.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: -57% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.15% against 1.08%).
- Against the market: long side 0.87% a year (Sharpe 0.62), short side 0.20% (Sharpe 0.19; positive = its names lagged the market); long share 81%. Raw: long 8.74%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.20% | 0.23 | 0.32 |
| mid | 61% | 0.66% | 0.78 | 0.32 |
| high | 21% | 0.22% | 0.28 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.082% | -7.6% | 2285 |
| DXCM@2005-04-14 | DXCM | 0.036% | 3.3% | 2517 |
| REGN@2004-01-02 | REGN | -0.034% | -3.1% | 2517 |
| TWOU@2014-03-28 | TWOU | 0.033% | 3.0% | 1595 |
| ADPT@2014-06-25 | ADPT | 0.032% | 3.0% | 275 |
| NVCR@2015-10-02 | NVCR | 0.032% | 2.9% | 1113 |
| SGMO@2004-01-02 | SGMO | 0.032% | 2.9% | 1890 |
| TSLA@2010-06-29 | TSLA | 0.030% | 2.8% | 2517 |
| SM@2004-01-02 | SM | -0.030% | -2.8% | 2307 |
| FIZ@2004-01-02 | FIZZ | 0.030% | 2.8% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00162 | 172.2% | 0.2782% | 2.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00166 | 134.8% | -0.2232% | -2.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00187 | 103.9% | -0.1949% | -1.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00165 | 92.7% | -0.1530% | -1.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00150 | -92.8% | 0.1395% | 1.3% | yes |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00139 | 92.8% | -0.1289% | -1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00104 | 120.1% | 0.1249% | 1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00110 | 112.4% | -0.1236% | -1.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00131 | 88.3% | 0.1157% | 1.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00121 | 95.1% | -0.1147% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.55 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **59,530**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
