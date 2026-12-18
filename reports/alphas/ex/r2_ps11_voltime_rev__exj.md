# r2_ps11_voltime_rev__exj

PS11 main with PS6's jump days (|z| > 3 on dollar volume > 2x norm) on the clock but their move left out.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.96 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.13 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.39 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.39 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 18.3% |
| cost-model cost a year | 5.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.49% / 1.09% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.95 | 0.75 |
| residual Sharpe after momentum and reversal | 0.65 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.76 |
| rank IC x 100 | 0.02 | 0.12 |
| IC t-stat | 0.13 | 0.63 |
| P&L t-stat, gross, unsmoothed | 2.39 | 2.07 |
| Sharpe, gross, best-net half-life | 0.72 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.01 |
| best-net half-life | 10 | 20 |
| style R² | 0.57 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.95 | **0.65** | 0.00 | 0.82 | 0.90 |
| unsmoothed (h0) | 0.95 | 0.65 | 0.00 | 0.82 | 0.90 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.36 | 0.07 | -0.13 | 0.07 | 0.27 | -0.26 | -0.62 | -0.07 | -0.28 | 0.15 | 0.25 | 0.16 | 0.17 | -0.02 | 0.57 | -1.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.39 | 0.95 | -4.51% | 7.33% | 58.1% |
| 2 | -0.46 | 0.86 | -1.56% | 4.24% | 33.7% |
| 5 | -0.16 | 0.78 | -0.56% | 3.05% | 24.2% |
| 10 | 0.01 | 0.72 | 0.03% | 2.30% | 18.3% |
| 20 | 0.01 | 0.54 | 0.03% | 1.71% | 13.6% |
| 40 | -0.09 | 0.30 | -0.34% | 1.27% | 10.1% |
| 60 | -0.16 | 0.17 | -0.66% | 1.09% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.00 | -0.05 | -0.16 | -0.12 | -0.07 | -0.12 | -0.09 | -0.06 | 0.09 | 0.13 | 0.04 | -0.06 | -0.14 | -0.07 | -0.02 | -0.05 | -0.06 | -0.13 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 2.36 | -2.60 | 2.36 | -2.60 | 1.40 | 0.15 |
| 2013 | 0.28 | 2.76 | -3.06 | 2.76 | -3.06 | 0.58 | -0.96 |
| 2014 | -0.26 | -0.24 | -4.15 | -0.24 | -4.15 | -0.40 | -1.36 |
| 2015 | -0.12 | 0.78 | -2.49 | 0.78 | -2.49 | -0.54 | -1.34 |
| 2016 | -0.44 | -0.35 | -3.74 | -0.35 | -3.74 | 1.18 | 0.17 |
| 2017 | 0.20 | 0.91 | -3.29 | 0.91 | -3.29 | 1.54 | 0.28 |
| 2018 | 0.23 | 1.02 | -2.87 | 1.02 | -2.87 | 0.16 | -0.96 |
| 2019 | -0.63 | -0.63 | -4.05 | -0.63 | -4.05 | 2.14 | 1.11 |
| 2020 | 0.78 | 2.38 | 1.36 | 2.38 | 1.36 | 1.06 | 0.74 |
| 2021 | -0.00 | 0.61 | -1.29 | 0.61 | -1.29 | 1.11 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.95

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 3.00% against 3.07%).
- Against the market: long side 1.70% a year (Sharpe 0.94), short side 1.37% (Sharpe 0.89; positive = its names lagged the market); long share 55%. Raw: long 9.58%, short -6.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.61% | 0.49 | 0.34 |
| mid | 41% | 1.27% | 0.96 | 0.34 |
| high | 39% | 1.18% | 0.91 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.041% | -1.3% | 2285 |
| GCO@2004-01-02 | GCO | 0.035% | 1.1% | 2517 |
| VRX@2004-01-02 | BHC | 0.033% | 1.1% | 2517 |
| CVI@2007-10-23 | CVI | -0.031% | -1.0% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.029% | 0.9% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.028% | -0.9% | 2013 |
| HYH@2014-11-03 | AVNS | 0.028% | 0.9% | 1552 |
| CWEI@2004-01-02 |  | -0.028% | -0.9% | 1337 |
| SLCA@2012-02-01 | SLCA | 0.026% | 0.9% | 1740 |
| HOLI@2008-08-01 | HOLI | 0.026% | 0.8% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00103 | 171.6% | 0.1775% | 0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00056 | 281.1% | -0.1585% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1349% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00066 | 193.5% | 0.1279% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00109 | 108.0% | -0.1182% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00095 | 119.6% | 0.1137% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00098 | 109.7% | 0.1075% | 0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00050 | 199.7% | -0.0991% | -0.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00094 | 103.9% | -0.0981% | -0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00078 | 124.5% | 0.0972% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | 0.06 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **8,640**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
