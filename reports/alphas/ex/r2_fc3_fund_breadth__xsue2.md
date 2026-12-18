# r2_fc3_fund_breadth__xsue2

The main score minus its cross-sectional fit on the ranks of EPS SUE and revenue SUE.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -72% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.55 |
| IC t-stat (Newey-West, 10 lags) | 4.56 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 4.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.55 |
| residual Sharpe after momentum and reversal | 0.40 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.59 |
| rank IC x 100 | 0.32 | 0.37 |
| IC t-stat | 4.56 | 4.88 |
| P&L t-stat, gross, unsmoothed | 1.52 | 1.71 |
| Sharpe, gross, best-net half-life | 0.23 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.40** | 0.10 | -0.01 | 0.11 |
| unsmoothed (h0) | 0.48 | 0.40 | 0.10 | -0.01 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.08 | -0.10 | 0.02 | 0.00 | -0.15 | 0.23 | 0.01 | -0.08 | 0.15 | -0.02 | 0.00 | 0.04 | 0.08 | 0.14 | 0.16 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.48 | -0.31% | 0.71% | 5.7% |
| 2 | -0.21 | 0.36 | -0.29% | 0.53% | 4.2% |
| 5 | -0.24 | 0.29 | -0.32% | 0.46% | 3.7% |
| 10 | -0.24 | 0.25 | -0.33% | 0.42% | 3.3% |
| 20 | -0.25 | 0.21 | -0.34% | 0.38% | 3.0% |
| 40 | -0.19 | 0.22 | -0.27% | 0.34% | 2.7% |
| 60 | -0.16 | 0.23 | -0.23% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.29 | 0.27 | 0.27 | 0.27 | 0.24 | 0.24 | 0.25 | 0.24 | 0.24 | 0.25 | 0.23 | 0.24 | 0.23 | 0.22 | 0.21 | 0.21 | 0.21 | 0.19 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.67 | 1.84 | 1.11 | 1.84 | 1.11 | 0.81 | 0.40 |
| 2013 | 0.22 | 0.48 | -0.48 | 0.48 | -0.48 | 0.55 | 0.08 |
| 2014 | 0.41 | 1.14 | 0.29 | 1.14 | 0.29 | 0.64 | 0.18 |
| 2015 | 0.45 | 0.51 | -0.26 | 0.51 | -0.26 | 0.22 | -0.23 |
| 2016 | 0.26 | -0.99 | -1.73 | -0.99 | -1.73 | -0.86 | -1.28 |
| 2017 | 1.00 | 2.91 | 2.19 | 2.91 | 2.19 | 2.17 | 1.81 |
| 2018 | 0.29 | 0.15 | -0.54 | 0.15 | -0.54 | -0.11 | -0.51 |
| 2019 | -0.28 | -0.09 | -0.92 | -0.09 | -0.92 | -1.51 | -1.98 |
| 2020 | -0.18 | -2.42 | -3.14 | -2.42 | -3.14 | -2.67 | -3.10 |
| 2021 | 0.44 | 1.57 | 1.06 | 1.57 | 1.06 | 2.29 | 2.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: -72% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.67% against 0.65%).
- Against the market: long side 0.65% a year (Sharpe 0.60), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 102%. Raw: long 8.52%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.23% | 0.29 | 0.32 |
| mid | 32% | 0.21% | 0.27 | 0.33 |
| high | 32% | 0.21% | 0.30 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.062% | 9.5% | 985 |
| GME@2004-01-02 | GME | -0.038% | -5.9% | 2285 |
| NFLX@2004-01-02 | NFLX | -0.033% | -5.1% | 2517 |
| REGN@2004-01-02 | REGN | -0.031% | -4.7% | 2517 |
| CLF@2004-01-02 | CLF | -0.031% | -4.7% | 2223 |
| SM@2004-01-02 | SM | -0.030% | -4.6% | 2307 |
| FIZ@2004-01-02 | FIZZ | 0.029% | 4.5% | 1471 |
| SPWRA@2008-09-30 | SPWR | 0.029% | 4.5% | 2331 |
| MSG@2010-02-10 |  | 0.028% | 4.3% | 2411 |
| CONN@2004-01-02 | CONN | 0.027% | 4.2% | 1970 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00147 | 172.2% | 0.2529% | 3.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 230.9% | 0.1924% | 3.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00113 | 120.1% | 0.1359% | 2.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00111 | 112.4% | -0.1249% | -1.9% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00154 | 74.6% | 0.1150% | 1.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00108 | 103.9% | -0.1122% | -1.7% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00121 | 92.8% | -0.1120% | -1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00083 | 134.8% | -0.1113% | -1.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00118 | -92.8% | 0.1095% | 1.7% | yes |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00128 | 84.2% | -0.1074% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.30 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **60,538**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
