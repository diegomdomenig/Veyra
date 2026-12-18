# r2_fc3_fund_breadth__tenq_n4

__tenq where at least 4 of its 5 signals are available (coverage rule check; at least 3 in __tenq).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -81% / 11% / 10% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 2.17 |
| IC t-stat (Newey-West, 10 lags) | 6.35 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 14% |
| event IC (scored names only), mean / t-stat | 0.0062 / 6.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / 0.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.51 |
| residual Sharpe after momentum and reversal | 0.46 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.56 |
| rank IC x 100 | 0.57 | 0.61 |
| IC t-stat | 6.35 | 6.22 |
| P&L t-stat, gross, unsmoothed | 1.83 | 1.53 |
| Sharpe, gross, best-net half-life | 0.58 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.46** | 0.24 | 0.00 | 0.37 |
| unsmoothed (h0) | 0.60 | 0.46 | 0.24 | 0.00 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.15 | 0.04 | 0.02 | -0.03 | -0.04 | 0.52 | -0.04 | 0.15 | 0.15 | -0.26 | -0.23 | -0.11 | -0.11 | 0.39 | 0.41 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.60 | 0.24% | 0.56% | 4.4% |
| 2 | 0.02 | 0.43 | 0.04% | 0.47% | 3.8% |
| 5 | 0.00 | 0.38 | 0.01% | 0.44% | 3.5% |
| 10 | 0.05 | 0.41 | 0.09% | 0.41% | 3.3% |
| 20 | 0.13 | 0.47 | 0.24% | 0.38% | 3.0% |
| 40 | 0.23 | 0.55 | 0.43% | 0.34% | 2.7% |
| 60 | 0.27 | 0.58 | 0.51% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.51 | 0.49 | 0.48 | 0.47 | 0.46 | 0.46 | 0.46 | 0.45 | 0.45 | 0.45 | 0.45 | 0.46 | 0.45 | 0.44 | 0.43 | 0.44 | 0.44 | 0.42 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.01 | 2.87 | 2.21 | 2.87 | 2.21 | 2.08 | 1.64 |
| 2013 | 0.38 | 1.07 | 0.34 | 1.07 | 0.34 | 0.89 | 0.44 |
| 2014 | 0.61 | 1.39 | 0.71 | 1.39 | 0.71 | 2.30 | 1.84 |
| 2015 | 0.82 | 0.88 | 0.34 | 0.88 | 0.34 | 0.66 | 0.30 |
| 2016 | 0.40 | -1.01 | -1.53 | -1.01 | -1.53 | -0.80 | -1.11 |
| 2017 | 1.10 | 2.62 | 2.13 | 2.62 | 2.13 | 2.01 | 1.73 |
| 2018 | 0.72 | 1.46 | 0.91 | 1.46 | 0.91 | 1.11 | 0.77 |
| 2019 | -0.05 | 0.06 | -0.47 | 0.06 | -0.47 | -1.60 | -1.96 |
| 2020 | -0.15 | -1.77 | -2.04 | -1.77 | -2.04 | -1.32 | -1.53 |
| 2021 | 0.86 | 2.13 | 1.71 | 2.13 | 1.71 | 2.55 | 2.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: -81% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.11% against 1.05%).
- Against the market: long side 0.88% a year (Sharpe 0.60), short side 0.15% (Sharpe 0.14; positive = its names lagged the market); long share 85%. Raw: long 8.75%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.18% | 0.21 | 0.32 |
| mid | 44% | 0.46% | 0.50 | 0.32 |
| high | 39% | 0.41% | 0.45 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.064% | -6.1% | 2285 |
| NVCR@2015-10-02 | NVCR | 0.037% | 3.6% | 1113 |
| TUP@2004-01-02 | TUP | 0.036% | 3.5% | 2368 |
| CWH@2016-10-07 | CWH | 0.035% | 3.4% | 958 |
| REGN@2004-01-02 | REGN | -0.035% | -3.3% | 2517 |
| SM@2004-01-02 | SM | -0.035% | -3.3% | 2307 |
| ADPT@2014-06-25 | ADPT | 0.034% | 3.2% | 356 |
| IMGN@2004-01-02 | IMGN | 0.033% | 3.1% | 1298 |
| TWOU@2014-03-28 | TWOU | 0.032% | 3.1% | 1595 |
| SOLR@2008-07-24 |  | 0.031% | 3.0% | 404 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00162 | 172.2% | 0.2794% | 2.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00138 | 134.8% | -0.1864% | -1.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00162 | 103.9% | -0.1688% | -1.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00164 | -92.8% | 0.1518% | 1.4% | yes |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00139 | 92.8% | -0.1290% | -1.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00137 | 92.7% | -0.1269% | -1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00093 | 130.4% | -0.1213% | -1.2% |  |
| 2019-02-22 | STMP@2004-01-02 | STMP | -0.00205 | -57.8% | 0.1186% | 1.1% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.00155 | -73.5% | -0.1140% | -1.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00131 | 84.2% | -0.1100% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.56 | 0.64 |

## Trials

Trials in this window, every evaluation counted: **59,894**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
