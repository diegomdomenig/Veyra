# r2_fq66_value_remeasured_composite__xold

Rank of the main score less its fit on the rank of the rebuilt old composite (__ctrl_old): what the remeasurement adds at equal plain value.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.00 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.44 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 138% / 11% / -7% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.35 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.34 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.36 |
| residual Sharpe after momentum and reversal | 1.00 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.39 |
| rank IC x 100 | 0.03 | 0.21 |
| IC t-stat | 0.35 | 1.72 |
| P&L t-stat, gross, unsmoothed | 1.34 | 1.05 |
| Sharpe, gross, best-net half-life | 0.38 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.04 |
| best-net half-life | 2 | 2 |
| style R² | 0.56 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **1.00** | -0.27 | -0.05 | 0.40 |
| unsmoothed (h0) | 0.47 | 1.00 | -0.27 | -0.05 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.04 | -0.27 | -0.03 | 0.08 | -0.17 | -0.60 | 0.15 | -0.43 | -0.05 | 0.39 | 0.23 | 0.27 | 0.13 | -0.42 | 0.56 | 0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.47 | -0.18% | 0.82% | 6.5% |
| 2 | 0.04 | 0.38 | 0.07% | 0.42% | 3.3% |
| 5 | 0.03 | 0.33 | 0.06% | 0.34% | 2.7% |
| 10 | 0.01 | 0.29 | 0.02% | 0.30% | 2.4% |
| 20 | -0.01 | 0.26 | -0.01% | 0.28% | 2.2% |
| 40 | -0.02 | 0.24 | -0.04% | 0.26% | 2.1% |
| 60 | -0.03 | 0.24 | -0.05% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.01 | 0.01 | 0.00 | -0.01 | -0.01 | -0.01 | -0.02 | -0.02 | -0.02 | -0.02 | -0.02 | -0.03 | -0.03 | -0.03 | -0.04 | -0.05 | -0.04 | -0.04 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | -0.42 | -1.29 | -0.42 | -1.29 | -0.52 | -1.07 |
| 2013 | 0.18 | 0.61 | -0.36 | 0.61 | -0.36 | 0.39 | -0.19 |
| 2014 | 0.25 | 0.97 | 0.06 | 0.97 | 0.06 | 0.81 | 0.26 |
| 2015 | -0.07 | 0.59 | -0.02 | 0.59 | -0.02 | 0.45 | 0.08 |
| 2016 | 0.56 | 2.11 | 1.54 | 2.11 | 1.54 | 1.93 | 1.58 |
| 2017 | -0.15 | -0.28 | -0.84 | -0.28 | -0.84 | -0.36 | -0.71 |
| 2018 | 0.35 | 1.40 | 0.80 | 1.40 | 0.80 | 1.23 | 0.85 |
| 2019 | -0.50 | -0.13 | -0.75 | -0.13 | -0.75 | -0.14 | -0.53 |
| 2020 | -0.76 | -0.53 | -0.89 | -0.53 | -0.89 | -0.61 | -0.83 |
| 2021 | 0.38 | 1.30 | 0.80 | 1.30 | 0.80 | 1.38 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: 138% of the gross P&L (11% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.84% against 0.90%).
- Against the market: long side 0.67% a year (Sharpe 0.55), short side 0.23% (Sharpe 0.19; positive = its names lagged the market); long share 74%. Raw: long 8.55%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 101% | 0.90% | 0.92 | 0.32 |
| mid | -30% | -0.27% | -0.26 | 0.33 |
| high | 29% | 0.26% | 0.27 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.056% | 6.2% | 2327 |
| BOOT@2014-10-30 | BOOT | -0.044% | -4.9% | 1471 |
| BYD@2004-01-02 | BYD | -0.041% | -4.5% | 2471 |
| GES@2004-01-02 | GES | 0.039% | 4.3% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.038% | -4.3% | 2478 |
| MED@2004-01-02 | MED | 0.038% | 4.2% | 2465 |
| SKYW@2004-01-02 | SKYW | -0.037% | -4.1% | 2479 |
| CD@2004-01-02 | CAR | 0.037% | 4.1% | 2517 |
| QDEL@2004-01-02 | QDEL | -0.035% | -4.0% | 2473 |
| GNRC@2010-02-11 | GNRC | -0.035% | -3.9% | 2469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00128 | 193.5% | 0.2483% | 2.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00122 | 171.6% | 0.2096% | 2.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00058 | 281.1% | -0.1619% | -1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00063 | 230.9% | -0.1456% | -1.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00166 | 87.7% | 0.1454% | 1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00095 | 146.0% | -0.1383% | -1.5% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00158 | 83.9% | 0.1326% | 1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00114 | 112.4% | -0.1286% | -1.4% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00171 | 75.0% | 0.1284% | 1.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00152 | 83.0% | 0.1262% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.01 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **75,686**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
