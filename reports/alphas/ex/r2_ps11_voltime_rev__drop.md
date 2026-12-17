# r2_ps11_voltime_rev__drop

PS11 main with the boundary day left out.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.42 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.86 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.11 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.17 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.93 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 15.0% |
| cost-model cost a year | 4.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / 0.80% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.85 | 0.70 |
| residual Sharpe after momentum and reversal | 0.42 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.71 |
| rank IC x 100 | 0.02 | 0.13 |
| IC t-stat | 0.11 | 0.73 |
| P&L t-stat, gross, unsmoothed | 2.17 | 1.99 |
| Sharpe, gross, best-net half-life | 0.53 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.62 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.85 | **0.42** | -0.00 | 0.79 | 0.86 |
| unsmoothed (h0) | 0.85 | 0.42 | -0.00 | 0.79 | 0.86 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.38 | 0.05 | -0.13 | 0.06 | 0.23 | -0.47 | -0.51 | -0.18 | -0.30 | 0.20 | 0.31 | 0.21 | 0.09 | -0.12 | 0.62 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.93 | 0.85 | -6.16% | 8.63% | 68.5% |
| 2 | -0.65 | 0.82 | -2.25% | 4.85% | 38.5% |
| 5 | -0.26 | 0.76 | -0.95% | 3.43% | 27.2% |
| 10 | -0.05 | 0.71 | -0.19% | 2.56% | 20.3% |
| 20 | -0.03 | 0.53 | -0.11% | 1.88% | 15.0% |
| 40 | -0.12 | 0.28 | -0.50% | 1.40% | 11.1% |
| 60 | -0.20 | 0.14 | -0.83% | 1.19% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.01 | -0.05 | -0.16 | -0.14 | -0.08 | -0.15 | -0.13 | -0.07 | 0.04 | 0.14 | 0.06 | -0.06 | -0.13 | -0.07 | -0.01 | -0.06 | -0.05 | -0.09 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 2.58 | -3.23 | 2.58 | -3.23 | 1.55 | 0.67 |
| 2013 | 0.30 | 2.53 | -4.40 | 2.53 | -4.40 | 0.23 | -0.88 |
| 2014 | -0.31 | -0.51 | -5.28 | -0.51 | -5.28 | -0.65 | -1.37 |
| 2015 | -0.05 | 0.79 | -3.13 | 0.79 | -3.13 | -0.92 | -1.48 |
| 2016 | -0.43 | -0.44 | -4.50 | -0.44 | -4.50 | 1.24 | 0.44 |
| 2017 | 0.13 | 0.57 | -4.56 | 0.57 | -4.56 | 0.87 | -0.04 |
| 2018 | 0.16 | 0.94 | -3.80 | 0.94 | -3.80 | -0.16 | -0.93 |
| 2019 | -0.58 | -0.75 | -5.00 | -0.75 | -5.00 | 2.04 | 1.27 |
| 2020 | 0.80 | 2.33 | 1.13 | 2.33 | 1.13 | 0.82 | 0.56 |
| 2021 | -0.11 | 0.33 | -1.86 | 0.33 | -1.86 | 0.98 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.85

- Top 1% of name-days: 64% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 2.66% against 2.72%).
- Against the market: long side 1.39% a year (Sharpe 0.79), short side 1.34% (Sharpe 0.87; positive = its names lagged the market); long share 51%. Raw: long 9.24%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.56% | 0.45 | 0.34 |
| mid | 41% | 1.11% | 0.86 | 0.33 |
| high | 39% | 1.05% | 0.81 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.067% | -2.5% | 2285 |
| VRX@2004-01-02 | BHC | 0.035% | 1.3% | 2517 |
| GCO@2004-01-02 | GCO | 0.034% | 1.3% | 2517 |
| CWEI@2004-01-02 |  | -0.032% | -1.2% | 1337 |
| SLCA@2012-02-01 | SLCA | 0.030% | 1.1% | 1740 |
| CSTM@2013-05-23 | CSTM | 0.030% | 1.1% | 1702 |
| CVI@2007-10-23 | CVI | -0.027% | -1.0% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.026% | 1.0% | 2517 |
| NAHC@2005-04-21 | HOLI | 0.026% | 0.9% | 2390 |
| MXWL@2004-01-02 | MXWL | -0.025% | -0.9% | 901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00099 | 171.6% | 0.1704% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00081 | 193.5% | 0.1562% | 0.6% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00053 | 281.1% | -0.1499% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00109 | 134.8% | -0.1464% | -0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00118 | 109.7% | 0.1299% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00085 | 145.0% | 0.1235% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00096 | 119.6% | 0.1145% | 0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00118 | 92.7% | -0.1090% | -0.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00117 | -87.3% | -0.1021% | -0.4% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00097 | 103.9% | -0.1009% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.05 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **4,356**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
