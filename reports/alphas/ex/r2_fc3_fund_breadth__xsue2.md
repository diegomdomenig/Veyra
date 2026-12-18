# r2_fc3_fund_breadth__xsue2

The main score minus its cross-sectional fit on the ranks of EPS SUE and revenue SUE.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -78% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.52 |
| IC t-stat (Newey-West, 10 lags) | 4.48 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 4.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / -0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.52 |
| residual Sharpe after momentum and reversal | 0.37 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.56 |
| rank IC x 100 | 0.32 | 0.36 |
| IC t-stat | 4.48 | 4.79 |
| P&L t-stat, gross, unsmoothed | 1.43 | 1.62 |
| Sharpe, gross, best-net half-life | 0.21 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.37** | 0.10 | -0.01 | 0.10 |
| unsmoothed (h0) | 0.45 | 0.37 | 0.10 | -0.01 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.08 | -0.10 | 0.02 | 0.01 | -0.15 | 0.23 | 0.02 | -0.08 | 0.15 | -0.02 | 0.00 | 0.04 | 0.08 | 0.14 | 0.16 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.45 | -0.36% | 0.71% | 5.7% |
| 2 | -0.25 | 0.33 | -0.33% | 0.53% | 4.2% |
| 5 | -0.27 | 0.26 | -0.36% | 0.46% | 3.7% |
| 10 | -0.27 | 0.22 | -0.37% | 0.42% | 3.3% |
| 20 | -0.27 | 0.18 | -0.38% | 0.38% | 3.0% |
| 40 | -0.22 | 0.20 | -0.31% | 0.34% | 2.7% |
| 60 | -0.18 | 0.21 | -0.27% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.29 | 0.27 | 0.26 | 0.26 | 0.24 | 0.24 | 0.24 | 0.24 | 0.24 | 0.24 | 0.23 | 0.23 | 0.23 | 0.21 | 0.20 | 0.21 | 0.20 | 0.19 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.67 | 1.80 | 1.07 | 1.80 | 1.07 | 0.81 | 0.40 |
| 2013 | 0.21 | 0.49 | -0.47 | 0.49 | -0.47 | 0.49 | 0.02 |
| 2014 | 0.40 | 1.21 | 0.36 | 1.21 | 0.36 | 0.70 | 0.25 |
| 2015 | 0.44 | 0.47 | -0.30 | 0.47 | -0.30 | 0.18 | -0.28 |
| 2016 | 0.26 | -0.99 | -1.74 | -0.99 | -1.74 | -0.82 | -1.23 |
| 2017 | 0.99 | 2.88 | 2.16 | 2.88 | 2.16 | 2.12 | 1.77 |
| 2018 | 0.28 | 0.15 | -0.55 | 0.15 | -0.55 | -0.11 | -0.51 |
| 2019 | -0.28 | -0.17 | -1.00 | -0.17 | -1.00 | -1.61 | -2.08 |
| 2020 | -0.20 | -2.46 | -3.18 | -2.46 | -3.18 | -2.67 | -3.09 |
| 2021 | 0.42 | 1.45 | 0.93 | 1.45 | 0.93 | 2.20 | 1.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: -78% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.63% against 0.61%).
- Against the market: long side 0.63% a year (Sharpe 0.59), short side -0.04% (Sharpe -0.04; positive = its names lagged the market); long share 106%. Raw: long 8.51%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.20% | 0.26 | 0.32 |
| mid | 30% | 0.18% | 0.24 | 0.33 |
| high | 36% | 0.22% | 0.31 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.062% | 10.2% | 985 |
| GME@2004-01-02 | GME | -0.038% | -6.3% | 2285 |
| NFLX@2004-01-02 | NFLX | -0.033% | -5.4% | 2517 |
| REGN@2004-01-02 | REGN | -0.031% | -5.0% | 2517 |
| CLF@2004-01-02 | CLF | -0.030% | -5.0% | 2223 |
| SM@2004-01-02 | SM | -0.030% | -5.0% | 2307 |
| FIZ@2004-01-02 | FIZZ | 0.029% | 4.8% | 1471 |
| SPWRA@2008-09-30 | SPWR | 0.029% | 4.8% | 2331 |
| MSG@2010-02-10 |  | 0.028% | 4.6% | 2411 |
| TROX@2012-06-18 | TROX | 0.027% | 4.5% | 1658 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00147 | 172.2% | 0.2523% | 4.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 230.9% | 0.1950% | 3.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00113 | 120.1% | 0.1354% | 2.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00110 | 112.4% | -0.1242% | -2.0% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00154 | 74.6% | 0.1150% | 1.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00121 | 92.8% | -0.1121% | -1.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00108 | 103.9% | -0.1118% | -1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00082 | 134.8% | -0.1112% | -1.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00118 | -92.8% | 0.1094% | 1.8% | yes |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00128 | 84.2% | -0.1074% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.29 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **20,848**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
