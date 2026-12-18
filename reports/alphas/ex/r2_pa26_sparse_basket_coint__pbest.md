# r2_pa26_sparse_basket_coint__pbest

Control (best pair): the spread z against the one name of the 30 candidates with the most negative pair ADF t, same gate.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.36 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 109% / 12% / 19% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.47 |
| IC t-stat (Newey-West, 10 lags) | -1.26 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.85 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -1.33 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 8.3% |
| cost-model cost a year | 2.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / 0.02% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.39 |
| residual Sharpe after momentum and reversal | 0.36 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.46 |
| rank IC x 100 | -0.12 | -0.20 |
| IC t-stat | -1.26 | -1.79 |
| P&L t-stat, gross, unsmoothed | 1.30 | 1.07 |
| Sharpe, gross, best-net half-life | 0.24 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.27 |
| best-net half-life | 10 | 10 |
| style R² | 0.55 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.36** | -0.15 | 0.21 | 0.40 |
| unsmoothed (h0) | 0.50 | 0.36 | -0.15 | 0.21 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.25 | -0.05 | -0.07 | 0.06 | 0.17 | -0.61 | -0.22 | -0.14 | -0.34 | 0.24 | 0.26 | 0.20 | 0.20 | -0.14 | 0.55 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.85 | 0.50 | -3.05% | 3.63% | 28.8% |
| 2 | -0.85 | 0.39 | -1.44% | 1.85% | 14.7% |
| 5 | -0.67 | 0.25 | -1.16% | 1.35% | 10.7% |
| 10 | -0.47 | 0.24 | -0.87% | 1.05% | 8.3% |
| 20 | -0.49 | 0.01 | -0.98% | 0.76% | 6.0% |
| 40 | -0.50 | -0.14 | -1.13% | 0.56% | 4.4% |
| 60 | -0.58 | -0.28 | -1.42% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.13 | -0.11 | -0.14 | -0.13 | -0.14 | -0.17 | -0.17 | -0.19 | -0.20 | -0.20 | -0.22 | -0.23 | -0.27 | -0.27 | -0.28 | -0.30 | -0.26 | -0.26 | -0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.98 | -0.52 | 1.98 | -0.52 | 1.36 | 0.68 |
| 2013 | -0.27 | -1.00 | -4.79 | -1.00 | -4.79 | -0.96 | -2.09 |
| 2014 | -0.19 | -1.10 | -4.40 | -1.10 | -4.40 | -1.04 | -2.13 |
| 2015 | -0.46 | -1.26 | -4.01 | -1.26 | -4.01 | -1.03 | -1.83 |
| 2016 | 0.15 | 0.33 | -2.38 | 0.33 | -2.38 | 1.22 | 0.35 |
| 2017 | -0.14 | -0.34 | -3.61 | -0.34 | -3.61 | -0.14 | -1.13 |
| 2018 | -0.41 | 0.13 | -2.85 | 0.13 | -2.85 | -0.54 | -1.41 |
| 2019 | -0.05 | 0.34 | -2.10 | 0.34 | -2.10 | 0.75 | 0.02 |
| 2020 | -0.07 | 1.86 | 0.43 | 1.86 | 0.43 | 0.92 | 0.51 |
| 2021 | 0.02 | 1.60 | -0.38 | 1.60 | -0.38 | 0.38 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: 109% of the gross P&L (12% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 0.97% against 0.83%).
- Against the market: long side 0.40% a year (Sharpe 0.37), short side 0.44% (Sharpe 0.38; positive = its names lagged the market); long share 47%. Raw: long 8.28%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.26% | 0.31 | 0.32 |
| mid | 10% | 0.08% | 0.09 | 0.33 |
| high | 59% | 0.49% | 0.59 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.051% | 6.2% | 1538 |
| NVAX@2004-01-02 | NVAX | -0.042% | -5.0% | 810 |
| GIII@2004-01-02 | GIII | 0.039% | 4.7% | 2208 |
| OXY@2004-01-02 | OXY | 0.038% | 4.6% | 2192 |
| AMKR@2004-01-02 | AMKR | 0.038% | 4.6% | 1239 |
| EURN@2015-01-23 | EURN | 0.037% | 4.5% | 1178 |
| HA@2004-01-02 | HA | -0.035% | -4.2% | 1758 |
| AIMT@2015-08-06 | AIMT | 0.034% | 4.1% | 679 |
| SUM@2015-03-12 | SUM | 0.032% | 3.9% | 1255 |
| AMC@2013-12-18 | AMC | -0.032% | -3.8% | 845 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | WHD@2018-02-08 | WHD | -0.01329 | 19.8% | -0.2633% | -3.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00079 | 281.1% | -0.2216% | -2.7% |  |
| 2020-04-06 | STNE@2018-10-25 | STNE | 0.00876 | 24.8% | 0.2172% | 2.6% |  |
| 2020-03-24 | BLI@2004-01-02 | BIG | -0.00636 | 32.7% | -0.2083% | -2.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00128 | 145.0% | 0.1849% | 2.2% |  |
| 2020-04-06 | MXL@2010-03-24 | MXL | 0.00578 | 31.5% | 0.1824% | 2.2% |  |
| 2020-04-06 | YEXT@2017-04-13 | YEXT | 0.01068 | 16.8% | 0.1789% | 2.2% |  |
| 2020-03-24 | DDS@2004-01-02 | DDS | -0.00541 | 32.3% | -0.1749% | -2.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00158 | 106.0% | 0.1672% | 2.0% |  |
| 2020-04-02 | DHT@2005-10-13 | DHT | -0.01040 | -16.0% | 0.1661% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.24 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **58,648**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
