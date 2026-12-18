# r2_ps11_voltime_rev__1530_vz

__1530 summing x/sqrt(q) (each day's move in volume-time units, q in [1/3, 3]) over the span, over sigma*sqrt(sessions spanned).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.33 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.86 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 77% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.45 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 17.9% |
| cost-model cost a year | 5.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.66% / 1.25% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.62 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.75 | 0.49 |
| residual Sharpe after momentum and reversal | 0.33 | -0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.63 |
| rank IC x 100 | 0.24 | 0.32 |
| IC t-stat | 1.45 | 1.61 |
| P&L t-stat, gross, unsmoothed | 2.08 | 1.51 |
| Sharpe, gross, best-net half-life | 0.74 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.03 |
| best-net half-life | 10 | 10 |
| style R² | 0.67 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.84 | **0.33** | -0.03 | 0.95 | 0.86 |
| unsmoothed (h0) | 0.75 | 0.18 | 0.01 | 0.80 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.38 | 0.08 | -0.12 | 0.08 | 0.27 | -0.24 | -0.71 | -0.05 | -0.28 | 0.14 | 0.26 | 0.15 | 0.17 | -0.01 | 0.67 | -1.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.50 | 0.75 | -5.49% | 7.99% | 63.4% |
| 2 | -0.34 | 0.84 | -1.30% | 4.26% | 33.8% |
| 5 | -0.04 | 0.80 | -0.16% | 3.02% | 24.0% |
| 10 | 0.10 | 0.74 | 0.40% | 2.26% | 17.9% |
| 20 | 0.07 | 0.55 | 0.28% | 1.66% | 13.2% |
| 40 | -0.06 | 0.30 | -0.24% | 1.23% | 9.8% |
| 60 | -0.14 | 0.16 | -0.61% | 1.05% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | -0.05 | -0.05 | -0.08 | -0.20 | -0.16 | -0.12 | -0.11 | -0.10 | -0.08 | 0.04 | 0.06 | 0.03 | -0.08 | -0.17 | -0.09 | -0.03 | -0.04 | -0.06 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.48 | -1.13 | 1.58 | -3.33 | 1.73 | 0.54 |
| 2013 | 0.20 | 1.70 | -1.39 | 1.17 | -4.38 | 0.61 | -0.82 |
| 2014 | 0.06 | -0.11 | -1.93 | -0.24 | -3.84 | -0.43 | -1.30 |
| 2015 | 0.31 | 0.30 | -1.31 | 0.66 | -2.60 | -0.62 | -1.36 |
| 2016 | 0.13 | 0.38 | -1.34 | 0.69 | -2.32 | 1.35 | 0.43 |
| 2017 | 0.56 | 1.27 | -1.09 | 1.20 | -3.30 | 1.33 | 0.13 |
| 2018 | 0.42 | 1.67 | -0.50 | 1.69 | -2.48 | 0.56 | -0.49 |
| 2019 | -0.31 | -0.07 | -1.87 | -0.96 | -4.39 | 1.86 | 0.85 |
| 2020 | 1.04 | 1.86 | 1.36 | 1.83 | 0.84 | 1.25 | 0.97 |
| 2021 | -0.02 | 0.56 | -0.39 | 0.22 | -1.58 | 0.86 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.84

- Top 1% of name-days: 77% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 3.19% against 3.21%).
- Against the market: long side 1.78% a year (Sharpe 0.82), short side 1.43% (Sharpe 0.81; positive = its names lagged the market); long share 55%. Raw: long 9.65%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.78% | 0.55 | 0.33 |
| mid | 42% | 1.36% | 0.90 | 0.34 |
| high | 33% | 1.07% | 0.70 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.032% | -1.0% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.029% | -0.9% | 2014 |
| CWEI@2004-01-02 |  | -0.029% | -0.9% | 1340 |
| UNFI@2004-01-02 | UNFI | -0.028% | -0.9% | 2517 |
| GCO@2004-01-02 | GCO | 0.027% | 0.8% | 2517 |
| X@2004-01-02 | X | -0.027% | -0.8% | 2517 |
| NX@2008-04-24 | NX | 0.026% | 0.8% | 2517 |
| INSM@2004-01-02 | INSM | 0.025% | 0.8% | 2055 |
| HOLI@2008-08-01 | HOLI | 0.025% | 0.8% | 2390 |
| SUPN@2012-05-01 | SUPN | 0.025% | 0.8% | 1638 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00079 | 281.1% | -0.2232% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00099 | 171.6% | 0.1702% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1442% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00104 | 134.8% | -0.1405% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00130 | 95.1% | -0.1233% | -0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00112 | 109.7% | 0.1230% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00095 | 124.5% | 0.1185% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 130.4% | 0.1110% | 0.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00113 | 95.2% | -0.1079% | -0.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00035 | 295.4% | 0.1039% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.75

- Top 1% of name-days: 47% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 2.75% against 2.74%).
- Against the market: long side 1.20% a year (Sharpe 0.60), short side 1.54% (Sharpe 0.88; positive = its names lagged the market); long share 44%. Raw: long 9.09%, short -6.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.30% | 0.94 | 0.33 |
| mid | 33% | 0.90% | 0.61 | 0.34 |
| high | 20% | 0.54% | 0.39 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.042% | -1.5% | 2285 |
| CWEI@2004-01-02 |  | -0.039% | -1.4% | 1336 |
| ICPT@2012-10-11 | ICPT | -0.039% | -1.4% | 2013 |
| GCO@2004-01-02 | GCO | 0.031% | 1.1% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.030% | 1.1% | 2390 |
| ZAGG@2009-11-10 | ZAGG | 0.028% | 1.0% | 1087 |
| MBI@2004-01-02 | MBI | -0.023% | -0.8% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.023% | 0.8% | 2517 |
| NX@2008-04-24 | NX | 0.023% | 0.8% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.022% | -0.8% | 984 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00061 | 281.1% | -0.1721% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00053 | 295.4% | 0.1572% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00101 | 134.8% | -0.1360% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00143 | 95.2% | -0.1359% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00089 | 145.0% | 0.1295% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00100 | 124.5% | 0.1242% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1232% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00052 | 230.9% | -0.1204% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 130.4% | 0.1162% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00101 | 109.7% | 0.1110% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.14 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **8,080**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
