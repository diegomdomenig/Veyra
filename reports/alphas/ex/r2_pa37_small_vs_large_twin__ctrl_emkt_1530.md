# r2_pa37_small_vs_large_twin__ctrl_emkt_1530

Control: __ctrl_emkt with the sum ending at 15:30 of t (the market as the replica, like for like with __1530).

Family PX-A, catalogue idea PA37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.09** |
| Sharpe, gross, unsmoothed | 1.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.79 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.13 / 1.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.13 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 2.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.70 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.14 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -2.05 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 18.2% |
| cost-model cost a year | 9.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / 0.88% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 47% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 0.86 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.09 | 0.86 |
| residual Sharpe after momentum and reversal | 0.79 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 0.90 |
| rank IC x 100 | 0.37 | 0.33 |
| IC t-stat | 2.13 | 1.74 |
| P&L t-stat, gross, unsmoothed | 2.70 | 2.28 |
| Sharpe, gross, best-net half-life | 0.63 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.04 |
| best-net half-life | 10 | 10 |
| style R² | 0.54 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.09 | **0.79** | 0.01 | 0.80 | 0.68 |
| unsmoothed (h0) | 1.09 | 0.79 | 0.01 | 0.80 | 0.68 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.35 | 0.04 | -0.10 | 0.06 | 0.22 | -0.21 | -0.64 | -0.02 | -0.27 | 0.13 | 0.23 | 0.12 | 0.16 | -0.00 | 0.54 | -1.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.14 | 1.09 | -4.10% | 7.80% | 61.9% |
| 2 | -0.42 | 0.83 | -1.50% | 4.27% | 33.9% |
| 5 | -0.24 | 0.70 | -0.84% | 3.05% | 24.2% |
| 10 | -0.10 | 0.63 | -0.34% | 2.29% | 18.2% |
| 20 | -0.12 | 0.44 | -0.43% | 1.74% | 13.8% |
| 40 | -0.25 | 0.17 | -0.94% | 1.34% | 10.6% |
| 60 | -0.32 | 0.05 | -1.22% | 1.16% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | -0.11 | -0.13 | -0.21 | -0.26 | -0.29 | -0.26 | -0.14 | -0.05 | 0.09 | 0.13 | 0.14 | 0.10 | 0.00 | -0.06 | -0.02 | 0.05 | -0.08 | -0.07 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 1.91 | -2.09 | 1.91 | -2.09 | 1.27 | 0.12 |
| 2013 | 0.35 | 1.74 | -2.99 | 1.74 | -2.99 | -0.82 | -2.23 |
| 2014 | 0.28 | 0.55 | -2.84 | 0.55 | -2.84 | -0.37 | -1.27 |
| 2015 | 0.28 | 0.64 | -2.37 | 0.64 | -2.37 | 0.05 | -0.78 |
| 2016 | 0.20 | 1.05 | -2.07 | 1.05 | -2.07 | 0.98 | 0.07 |
| 2017 | 0.39 | -0.32 | -3.92 | -0.32 | -3.92 | 0.96 | -0.10 |
| 2018 | 0.60 | 2.10 | -1.35 | 2.10 | -1.35 | 0.79 | -0.26 |
| 2019 | -0.37 | -0.63 | -3.87 | -0.63 | -3.87 | 0.67 | -0.31 |
| 2020 | 1.72 | 2.66 | 1.64 | 2.66 | 1.64 | 1.01 | 0.66 |
| 2021 | -0.12 | 0.54 | -1.37 | 0.54 | -1.37 | 1.35 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.09

- Top 1% of name-days: 40% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 3.98% against 3.94%).
- Against the market: long side 1.85% a year (Sharpe 0.79), short side 2.10% (Sharpe 0.82; positive = its names lagged the market); long share 47%. Raw: long 9.73%, short -5.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 2.71% | 1.14 | 0.66 |
| mid | 31% | 1.23% | 0.70 | 0.34 |
| high | 0% | 0.00% | 0.09 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KOP@2006-02-01 | KOP | 0.064% | 1.6% | 2469 |
| ICPT@2012-10-11 | ICPT | -0.062% | -1.6% | 297 |
| CWEI@2004-01-02 | CWEI | -0.062% | -1.6% | 1148 |
| HOLI@2008-08-01 | HOLI | 0.054% | 1.4% | 2374 |
| ZAGG@2009-11-10 | ZAGG | 0.050% | 1.3% | 1074 |
| KRYS@2017-09-20 | KRYS | 0.050% | 1.3% | 585 |
| GCO@2004-01-02 | GCO | 0.050% | 1.3% | 2208 |
| SGMS@2004-01-02 | SGMS | -0.046% | -1.2% | 1729 |
| CENX@2004-01-02 | CENX | 0.046% | 1.2% | 1338 |
| EBIX@2004-01-02 | EBIX | -0.046% | -1.2% | 2431 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00131 | 281.1% | -0.3674% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00207 | 145.0% | 0.2993% | 0.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00292 | 96.0% | -0.2805% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00145 | 193.5% | 0.2805% | 0.7% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00485 | 57.4% | 0.2785% | 0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00219 | 121.7% | 0.2669% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00198 | 130.4% | 0.2587% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00212 | 109.7% | 0.2330% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00099 | 230.9% | -0.2278% | -0.6% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | -0.00575 | -35.2% | 0.2021% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.24 | nan |

## Trials

Trials in this window, every evaluation counted: **82,420**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
