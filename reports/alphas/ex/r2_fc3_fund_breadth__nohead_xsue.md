# r2_fc3_fund_breadth__nohead_xsue

__nohead minus its cross-sectional fit on the ranks of EPS SUE and revenue SUE: the lines the headline does not show, beyond the surprises.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.42 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.53 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -77% / 11% / 13% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.63 |
| IC t-stat (Newey-West, 10 lags) | 4.76 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 4.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.57 |
| residual Sharpe after momentum and reversal | 0.42 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.61 |
| rank IC x 100 | 0.36 | 0.39 |
| IC t-stat | 4.76 | 4.97 |
| P&L t-stat, gross, unsmoothed | 1.54 | 1.73 |
| Sharpe, gross, best-net half-life | 0.35 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.42** | 0.12 | -0.01 | 0.15 |
| unsmoothed (h0) | 0.50 | 0.42 | 0.12 | -0.01 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | -0.06 | 0.03 | -0.01 | -0.12 | 0.30 | 0.04 | -0.04 | 0.15 | -0.08 | -0.06 | -0.04 | 0.04 | 0.18 | 0.19 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.50 | -0.20% | 0.65% | 5.2% |
| 2 | -0.17 | 0.36 | -0.25% | 0.50% | 4.0% |
| 5 | -0.20 | 0.29 | -0.29% | 0.45% | 3.6% |
| 10 | -0.19 | 0.27 | -0.28% | 0.42% | 3.3% |
| 20 | -0.16 | 0.27 | -0.24% | 0.38% | 3.0% |
| 40 | -0.06 | 0.33 | -0.09% | 0.34% | 2.7% |
| 60 | -0.03 | 0.35 | -0.04% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.32 | 0.30 | 0.29 | 0.29 | 0.27 | 0.27 | 0.27 | 0.27 | 0.27 | 0.27 | 0.27 | 0.27 | 0.27 | 0.26 | 0.25 | 0.24 | 0.24 | 0.23 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.68 | 2.05 | 1.36 | 2.05 | 1.36 | 1.64 | 1.23 |
| 2013 | 0.31 | 0.79 | -0.06 | 0.79 | -0.06 | 0.47 | 0.02 |
| 2014 | 0.41 | 1.37 | 0.58 | 1.37 | 0.58 | 1.48 | 1.01 |
| 2015 | 0.34 | -0.10 | -0.78 | -0.10 | -0.78 | -0.69 | -1.13 |
| 2016 | 0.28 | -0.95 | -1.61 | -0.95 | -1.61 | -0.32 | -0.69 |
| 2017 | 1.02 | 2.42 | 1.81 | 2.42 | 1.81 | 1.97 | 1.65 |
| 2018 | 0.47 | 0.84 | 0.23 | 0.84 | 0.23 | 0.27 | -0.09 |
| 2019 | -0.34 | -0.20 | -0.93 | -0.20 | -0.93 | -1.56 | -2.00 |
| 2020 | -0.19 | -2.35 | -2.95 | -2.35 | -2.95 | -2.43 | -2.83 |
| 2021 | 0.57 | 1.72 | 1.21 | 1.72 | 1.21 | 2.29 | 2.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: -77% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.73% against 0.70%).
- Against the market: long side 0.77% a year (Sharpe 0.64), short side -0.07% (Sharpe -0.07; positive = its names lagged the market); long share 111%. Raw: long 8.64%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.15% | 0.18 | 0.32 |
| mid | 58% | 0.41% | 0.52 | 0.33 |
| high | 21% | 0.15% | 0.21 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.057% | -8.1% | 2285 |
| REGN@2004-01-02 | REGN | -0.034% | -4.9% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.032% | 4.5% | 2331 |
| CONN@2004-01-02 | CONN | 0.031% | 4.4% | 1970 |
| ADPT@2014-06-25 | ADPT | 0.030% | 4.3% | 275 |
| FIZ@2004-01-02 | FIZZ | 0.030% | 4.2% | 1471 |
| MSG@2010-02-10 |  | 0.029% | 4.1% | 2246 |
| DXCM@2005-04-14 | DXCM | 0.029% | 4.1% | 2517 |
| SM@2004-01-02 | SM | -0.029% | -4.1% | 2307 |
| SGMO@2004-01-02 | SGMO | 0.029% | 4.1% | 1890 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00158 | 172.2% | 0.2718% | 3.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00125 | 134.8% | -0.1683% | -2.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00126 | 103.9% | -0.1306% | -1.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00107 | 120.1% | 0.1288% | 1.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00129 | -92.8% | 0.1196% | 1.7% | yes |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00129 | 92.8% | -0.1194% | -1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00124 | 92.7% | -0.1149% | -1.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00133 | 84.2% | -0.1123% | -1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00098 | 112.4% | -0.1097% | -1.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00122 | 88.3% | 0.1080% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.38 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **59,600**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
