# r2_ma63_subindustry_etf_momentum__oos_w252

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: as __oos, spread sums over rows t-252 .. t-1 (no skip), fit over 470 sessions.

Family MA, catalogue idea MA63; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.73** |
| Sharpe, gross, unsmoothed | 1.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.92 / 1.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.68 / 1.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 11% / 15% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.79 |
| IC t-stat (Newey-West, 10 lags) | 2.93 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 2.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.43 |
| Sharpe, net, traded one session later | 1.40 |
| Sharpe, net of the cost model ($100M) | 1.25 |
| annual return, net of 5 bps | 2.72% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.46% / 0.80% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 81% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.73 | 0.90 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 1.24 | 0.83 |
| residual Sharpe after momentum and reversal | 1.92 | 1.60 |
| Sharpe, gross, returns clipped at ±30% | 1.68 | 0.91 |
| rank IC x 100 | 0.46 | 0.91 |
| IC t-stat | 2.93 | 3.33 |
| P&L t-stat, gross, unsmoothed | 1.95 | 1.54 |
| Sharpe, gross, best-net half-life | 1.73 | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.43 | 0.76 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.73 | **1.92** | 0.18 | -0.06 | 0.27 |
| unsmoothed (h0) | 1.24 | 1.30 | 0.13 | -0.08 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.25 | -0.27 | -0.03 | -0.13 | 0.07 | -0.30 | 0.49 | 0.18 | -0.22 | 0.26 | 0.12 | 0.27 | 0.04 | 0.15 | -0.11 | 0.42 | 1.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 1.24 | 0.66% | 1.36% | 10.8% |
| 2 | 0.79 | 1.29 | 1.45% | 0.67% | 5.4% |
| 5 | 0.94 | 1.35 | 1.73% | 0.50% | 4.0% |
| 10 | 1.09 | 1.45 | 2.01% | 0.42% | 3.3% |
| 20 | 1.27 | 1.59 | 2.37% | 0.36% | 2.8% |
| 40 | 1.39 | 1.70 | 2.64% | 0.32% | 2.6% |
| 60 | 1.43 | 1.73 | 2.72% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.43 | 0.44 | 0.46 | 0.44 | 0.47 | 0.42 | 0.42 | 0.41 | 0.43 | 0.39 | 0.38 | 0.38 | 0.38 | 0.39 | 0.36 | 0.36 | 0.36 | 0.37 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.84 | 2.47 | 2.20 | 2.09 | 1.41 | 2.47 | 2.20 |
| 2023 | 0.08 | 0.75 | 0.40 | 0.06 | -1.15 | 0.75 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.73

- Top 1% of name-days: 22% of the gross P&L (11% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 1.68 (return a year 3.08% against 3.28%).
- Against the market: long side 2.46% a year (Sharpe 1.33), short side 0.80% (Sharpe 0.57; positive = its names lagged the market); long share 75%. Raw: long 3.39%, short -0.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.77% | 0.89 | 0.30 |
| mid | 22% | 0.72% | 0.84 | 0.31 |
| high | 55% | 1.79% | 1.54 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.143% | 4.4% | 481 |
| RETA@2016-05-26 |  | 0.133% | 4.0% | 439 |
| SNTA@2007-02-06 | MDGL | -0.124% | -3.8% | 501 |
| PRVB@2018-07-24 |  | 0.117% | 3.6% | 81 |
| IMGN@2004-01-02 | IMGN | 0.115% | 3.5% | 210 |
| RDFN@2017-07-28 | RDFN | 0.110% | 3.4% | 420 |
| CDLX@2018-02-09 | CDLX | -0.105% | -3.2% | 293 |
| BBIO@2019-06-27 | BBIO | 0.099% | 3.0% | 246 |
| CUTR@2004-03-31 | CUTR | -0.089% | -2.7% | 461 |
| HMST@2012-02-10 | HMST | 0.088% | 2.7% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00100 | 259.7% | 0.2597% | 4.0% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00088 | 268.1% | -0.2372% | -3.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00116 | 135.8% | 0.1571% | 2.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00079 | 198.9% | 0.1570% | 2.4% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00114 | 109.2% | 0.1240% | 1.9% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00114 | 93.9% | -0.1066% | -1.6% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00115 | 87.5% | 0.1011% | 1.5% |  |
| 2023-03-09 | SIVB@2004-01-02 | SIVB | -0.00160 | -60.4% | 0.0964% | 1.5% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00137 | 69.3% | -0.0951% | -1.5% |  |
| 2022-11-04 | INCR@2014-11-07 | SYNH | -0.00192 | -46.2% | 0.0889% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.24

- Top 1% of name-days: -1% of the gross P&L (10% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 2.18% against 2.27%).
- Against the market: long side 1.98% a year (Sharpe 1.08), short side 0.28% (Sharpe 0.19; positive = its names lagged the market); long share 88%. Raw: long 2.90%, short -0.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.40% | 0.46 | 0.30 |
| mid | 40% | 0.90% | 1.01 | 0.31 |
| high | 43% | 0.97% | 0.84 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.156% | -6.9% | 501 |
| RETA@2016-05-26 |  | 0.112% | 4.9% | 439 |
| SIVB@2004-01-02 |  | 0.098% | 4.3% | 314 |
| CDLX@2018-02-09 | CDLX | -0.097% | -4.3% | 293 |
| RDFN@2017-07-28 | RDFN | 0.088% | 3.9% | 420 |
| PRVB@2018-07-24 |  | 0.082% | 3.6% | 81 |
| FOXF@2013-08-08 | FOXF | 0.077% | 3.4% | 501 |
| SEDG@2015-03-26 | SEDG | 0.075% | 3.3% | 501 |
| TWLO@2016-06-23 | TWLO | 0.075% | 3.3% | 501 |
| KEY@2004-01-02 | KEY | 0.072% | 3.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00104 | 268.1% | -0.2776% | -6.2% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00072 | 259.7% | 0.1868% | 4.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00078 | 198.9% | 0.1551% | 3.4% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00117 | 87.5% | 0.1024% | 2.3% |  |
| 2023-03-09 | SIVB@2004-01-02 | SIVB | -0.00169 | -60.4% | 0.1018% | 2.3% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00092 | 109.2% | 0.1009% | 2.2% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.00174 | -55.0% | 0.0956% | 2.1% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00097 | 93.9% | -0.0907% | -2.0% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00130 | 68.4% | -0.0889% | -2.0% |  |
| 2023-11-24 | IRBT@2005-11-09 | IRBT | -0.00214 | 39.1% | -0.0836% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.49 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **6,532**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
