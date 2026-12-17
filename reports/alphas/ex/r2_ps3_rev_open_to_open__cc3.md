# r2_ps3_rev_open_to_open__cc3

Benchmark: minus the 3-day close-to-close residual move to t-1 over sigma*sqrt(3) (what __k3 must beat).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.46 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.91 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 17.2% |
| cost-model cost a year | 5.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.47% / 0.91% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.98 | 0.77 |
| residual Sharpe after momentum and reversal | 0.67 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.80 |
| rank IC x 100 | 0.17 | 0.31 |
| IC t-stat | 1.10 | 1.57 |
| P&L t-stat, gross, unsmoothed | 2.46 | 2.26 |
| Sharpe, gross, best-net half-life | 0.57 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.00 |
| best-net half-life | 20 | 20 |
| style R² | 0.63 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.98 | **0.67** | -0.01 | 0.79 | 0.75 |
| unsmoothed (h0) | 0.98 | 0.67 | -0.01 | 0.79 | 0.75 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.37 | 0.02 | -0.11 | 0.06 | 0.21 | -0.46 | -0.54 | -0.15 | -0.30 | 0.19 | 0.31 | 0.23 | 0.09 | -0.11 | 0.63 | -0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.91 | 0.98 | -6.50% | 9.59% | 76.1% |
| 2 | -0.67 | 0.91 | -2.52% | 5.68% | 45.1% |
| 5 | -0.24 | 0.84 | -0.95% | 3.98% | 31.6% |
| 10 | -0.03 | 0.77 | -0.11% | 2.95% | 23.4% |
| 20 | -0.01 | 0.57 | -0.05% | 2.17% | 17.2% |
| 40 | -0.13 | 0.29 | -0.58% | 1.62% | 12.8% |
| 60 | -0.21 | 0.14 | -1.00% | 1.38% | 11.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.08 | -0.05 | -0.12 | -0.04 | 0.05 | -0.13 | -0.18 | -0.13 | 0.06 | 0.22 | 0.07 | -0.07 | -0.11 | -0.04 | 0.05 | 0.03 | 0.06 | -0.14 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.80 | 3.94 | -2.21 | 3.94 | -2.21 | 2.04 | 1.14 |
| 2013 | 0.33 | 2.26 | -5.29 | 2.26 | -5.29 | 0.18 | -0.95 |
| 2014 | -0.06 | -0.14 | -4.84 | -0.14 | -4.84 | -0.76 | -1.49 |
| 2015 | 0.33 | 1.10 | -3.04 | 1.10 | -3.04 | -0.87 | -1.48 |
| 2016 | -0.38 | 0.15 | -4.15 | 0.15 | -4.15 | 1.17 | 0.33 |
| 2017 | 0.33 | 0.97 | -4.39 | 0.97 | -4.39 | 0.66 | -0.26 |
| 2018 | 0.28 | 1.63 | -3.22 | 1.63 | -3.22 | -0.13 | -0.97 |
| 2019 | -0.58 | -0.75 | -5.27 | -0.75 | -5.27 | 1.85 | 1.02 |
| 2020 | 0.81 | 2.15 | 0.89 | 2.15 | 0.89 | 0.90 | 0.62 |
| 2021 | -0.19 | 0.20 | -2.05 | 0.20 | -2.05 | 1.17 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.98

- Top 1% of name-days: 53% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 3.32% against 3.34%).
- Against the market: long side 1.81% a year (Sharpe 0.99), short side 1.54% (Sharpe 0.92; positive = its names lagged the market); long share 54%. Raw: long 9.66%, short -6.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.09% | 0.85 | 0.34 |
| mid | 40% | 1.33% | 0.95 | 0.34 |
| high | 27% | 0.91% | 0.67 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.052% | -1.6% | 2285 |
| SLCA@2012-02-01 | SLCA | 0.034% | 1.0% | 1740 |
| AVII@2004-01-02 | SRPT | -0.030% | -0.9% | 2325 |
| GCO@2004-01-02 | GCO | 0.029% | 0.9% | 2517 |
| CENX@2004-01-02 | CENX | 0.026% | 0.8% | 2078 |
| CAKE@2004-01-02 | CAKE | 0.026% | 0.8% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.026% | 0.8% | 1972 |
| XONE@2013-02-07 |  | -0.025% | -0.7% | 1125 |
| INSM@2004-01-02 | INSM | 0.025% | 0.7% | 2052 |
| PTEN@2004-01-02 | PTEN | 0.024% | 0.7% | 2096 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00081 | 295.4% | 0.2395% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00092 | 193.5% | 0.1777% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00076 | 230.9% | -0.1751% | -0.5% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00061 | 281.1% | -0.1720% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00113 | 134.8% | -0.1529% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00155 | 95.2% | -0.1475% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00095 | 145.0% | 0.1376% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00074 | 171.6% | 0.1277% | 0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00085 | 140.1% | 0.1197% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00096 | 121.7% | 0.1165% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.21 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **1,192**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
