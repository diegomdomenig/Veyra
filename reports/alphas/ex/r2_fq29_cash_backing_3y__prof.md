# r2_fq29_cash_backing_3y__prof

The main score among firms with positive 12-quarter net income only.

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.95 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 12% / 14% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 3.36 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 3.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.98 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.49 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 0.71% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 62% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.86 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.86 |
| residual Sharpe after momentum and reversal | 0.95 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.89 |
| rank IC x 100 | 0.24 | 0.27 |
| IC t-stat | 3.36 | 3.61 |
| P&L t-stat, gross, unsmoothed | 2.98 | 2.77 |
| Sharpe, gross, best-net half-life | 0.92 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.49 |
| best-net half-life | 0 | 0 |
| style R² | 0.05 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.95** | 0.03 | -0.03 | 0.02 |
| unsmoothed (h0) | 0.92 | 0.95 | 0.03 | -0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | -0.07 | 0.02 | 0.03 | -0.07 | 0.06 | 0.06 | -0.06 | 0.06 | -0.07 | -0.13 | -0.03 | -0.02 | -0.02 | 0.05 | 0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.49 | 0.92 | 0.65% | 0.31% | 2.4% |
| 2 | 0.45 | 0.85 | 0.59% | 0.27% | 2.2% |
| 5 | 0.42 | 0.81 | 0.56% | 0.26% | 2.1% |
| 10 | 0.42 | 0.80 | 0.55% | 0.26% | 2.0% |
| 20 | 0.38 | 0.77 | 0.50% | 0.25% | 2.0% |
| 40 | 0.37 | 0.75 | 0.49% | 0.25% | 1.9% |
| 60 | 0.37 | 0.75 | 0.48% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.22 | 0.21 | 0.20 | 0.21 | 0.21 | 0.20 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.20 | 0.19 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 1.13 | 0.67 | 1.13 | 0.67 | 1.13 | 0.67 |
| 2013 | 0.17 | 1.42 | 0.93 | 1.42 | 0.93 | 1.42 | 0.93 |
| 2014 | 0.69 | 1.31 | 0.88 | 1.31 | 0.88 | 1.31 | 0.88 |
| 2015 | 0.33 | 1.79 | 1.32 | 1.79 | 1.32 | 1.79 | 1.32 |
| 2016 | 0.42 | 1.29 | 0.90 | 1.29 | 0.90 | 1.29 | 0.90 |
| 2017 | 0.28 | 0.47 | 0.01 | 0.47 | 0.01 | 0.47 | 0.01 |
| 2018 | 0.34 | 1.08 | 0.68 | 1.08 | 0.68 | 1.08 | 0.68 |
| 2019 | -0.07 | 0.59 | 0.15 | 0.59 | 0.15 | 0.59 | 0.15 |
| 2020 | -0.45 | -1.04 | -1.49 | -1.04 | -1.49 | -1.04 | -1.49 |
| 2021 | 0.35 | 1.55 | 1.20 | 1.55 | 1.20 | 1.55 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: 43% of the gross P&L (12% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.20% against 1.20%).
- Against the market: long side 0.50% a year (Sharpe 0.35), short side 0.71% (Sharpe 0.52; positive = its names lagged the market); long share 41%. Raw: long 8.37%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.30% | 0.38 | 0.31 |
| mid | 39% | 0.46% | 0.58 | 0.32 |
| high | 37% | 0.44% | 0.61 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.085% | 7.1% | 2400 |
| MED@2004-01-02 | MED | 0.070% | 5.8% | 2426 |
| FTNT@2009-11-18 | FTNT | 0.062% | 5.1% | 2429 |
| TTD@2016-09-21 | TTD | -0.056% | -4.7% | 1070 |
| ADPT@2014-06-25 | ADPT | 0.054% | 4.5% | 420 |
| RUN@2015-08-05 | RUN | -0.052% | -4.3% | 999 |
| BCEI@2011-12-15 |  | 0.050% | 4.1% | 1356 |
| FTAI@2015-05-15 | FTAI | -0.049% | -4.1% | 442 |
| BOOT@2014-10-30 | BOOT | -0.048% | -4.0% | 1471 |
| CWH@2016-10-07 | CWH | 0.047% | 3.9% | 1041 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00211 | 146.0% | -0.3076% | -2.6% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00216 | 108.3% | 0.2344% | 2.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00185 | 87.7% | 0.1622% | 1.4% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00184 | 86.9% | -0.1601% | -1.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00173 | 91.1% | -0.1579% | -1.3% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.00263 | -57.2% | 0.1506% | 1.3% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00233 | -64.1% | 0.1497% | 1.2% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00195 | -68.0% | 0.1323% | 1.1% |  |
| 2021-08-09 | LCA@2019-06-06 | GNOG | -0.00257 | 50.8% | -0.1306% | -1.1% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00172 | 75.0% | 0.1292% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.22 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **38,124**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
