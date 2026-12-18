# r2_fc3_fund_breadth__nohead_xsue

__nohead minus its cross-sectional fit on the ranks of EPS SUE and revenue SUE: the lines the headline does not show, beyond the surprises.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -79% / 11% / 13% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.60 |
| IC t-stat (Newey-West, 10 lags) | 4.67 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 4.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / -0.00% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.54 |
| residual Sharpe after momentum and reversal | 0.40 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.58 |
| rank IC x 100 | 0.35 | 0.38 |
| IC t-stat | 4.67 | 4.86 |
| P&L t-stat, gross, unsmoothed | 1.47 | 1.66 |
| Sharpe, gross, best-net half-life | 0.33 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.40** | 0.12 | -0.01 | 0.14 |
| unsmoothed (h0) | 0.48 | 0.40 | 0.12 | -0.01 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | -0.06 | 0.03 | -0.01 | -0.12 | 0.30 | 0.04 | -0.04 | 0.15 | -0.08 | -0.07 | -0.05 | 0.03 | 0.18 | 0.19 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.48 | -0.23% | 0.65% | 5.2% |
| 2 | -0.20 | 0.33 | -0.28% | 0.50% | 4.0% |
| 5 | -0.23 | 0.27 | -0.32% | 0.45% | 3.6% |
| 10 | -0.21 | 0.26 | -0.30% | 0.42% | 3.3% |
| 20 | -0.18 | 0.25 | -0.26% | 0.38% | 3.0% |
| 40 | -0.08 | 0.31 | -0.13% | 0.34% | 2.7% |
| 60 | -0.05 | 0.33 | -0.08% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.31 | 0.29 | 0.29 | 0.28 | 0.26 | 0.27 | 0.26 | 0.26 | 0.27 | 0.27 | 0.26 | 0.27 | 0.26 | 0.25 | 0.24 | 0.24 | 0.24 | 0.22 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.68 | 2.00 | 1.31 | 2.00 | 1.31 | 1.58 | 1.16 |
| 2013 | 0.29 | 0.77 | -0.07 | 0.77 | -0.07 | 0.42 | -0.03 |
| 2014 | 0.40 | 1.37 | 0.58 | 1.37 | 0.58 | 1.53 | 1.06 |
| 2015 | 0.35 | -0.12 | -0.80 | -0.12 | -0.80 | -0.75 | -1.18 |
| 2016 | 0.28 | -0.94 | -1.60 | -0.94 | -1.60 | -0.27 | -0.65 |
| 2017 | 1.02 | 2.40 | 1.78 | 2.40 | 1.78 | 1.93 | 1.61 |
| 2018 | 0.46 | 0.83 | 0.22 | 0.83 | 0.22 | 0.25 | -0.12 |
| 2019 | -0.34 | -0.19 | -0.92 | -0.19 | -0.92 | -1.58 | -2.03 |
| 2020 | -0.21 | -2.38 | -2.99 | -2.38 | -2.99 | -2.41 | -2.81 |
| 2021 | 0.56 | 1.62 | 1.11 | 1.62 | 1.11 | 2.21 | 1.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: -79% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.70% against 0.67%).
- Against the market: long side 0.75% a year (Sharpe 0.62), short side -0.09% (Sharpe -0.08; positive = its names lagged the market); long share 114%. Raw: long 8.62%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.12% | 0.15 | 0.32 |
| mid | 57% | 0.39% | 0.49 | 0.32 |
| high | 25% | 0.16% | 0.23 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.058% | -8.6% | 2285 |
| REGN@2004-01-02 | REGN | -0.034% | -5.1% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.031% | 4.7% | 2331 |
| ADPT@2014-06-25 | ADPT | 0.030% | 4.5% | 275 |
| GCO@2004-01-02 | GCO | -0.030% | -4.5% | 2436 |
| FIZ@2004-01-02 | FIZZ | 0.030% | 4.4% | 1471 |
| CONN@2004-01-02 | CONN | 0.030% | 4.4% | 1970 |
| MSG@2010-02-10 |  | 0.029% | 4.4% | 2246 |
| DXCM@2005-04-14 | DXCM | 0.029% | 4.3% | 2517 |
| SGMO@2004-01-02 | SGMO | 0.029% | 4.3% | 1890 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00158 | 172.2% | 0.2717% | 4.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00125 | 134.8% | -0.1680% | -2.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00126 | 103.9% | -0.1306% | -2.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00107 | 120.1% | 0.1284% | 1.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00129 | -92.8% | 0.1195% | 1.8% | yes |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00128 | 92.8% | -0.1192% | -1.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00124 | 92.7% | -0.1148% | -1.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00133 | 84.2% | -0.1123% | -1.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00096 | 112.4% | -0.1081% | -1.6% |  |
| 2019-02-22 | STMP@2004-01-02 | STMP | -0.00187 | -57.8% | 0.1080% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.37 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **21,114**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
