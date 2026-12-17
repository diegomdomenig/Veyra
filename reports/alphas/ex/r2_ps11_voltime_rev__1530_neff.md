# r2_ps11_voltime_rev__1530_neff

__1530 over sigma*sqrt(sessions spanned) instead of sigma*sqrt m: a calendar z of the volume-clock move.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.43 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.88 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 1.81 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 1.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.13 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 18.2% |
| cost-model cost a year | 5.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.75% / 1.28% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.64 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.77 | 0.53 |
| residual Sharpe after momentum and reversal | 0.43 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.66 |
| rank IC x 100 | 0.29 | 0.39 |
| IC t-stat | 1.81 | 1.95 |
| P&L t-stat, gross, unsmoothed | 2.13 | 1.61 |
| Sharpe, gross, best-net half-life | 0.77 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.05 |
| best-net half-life | 10 | 10 |
| style R² | 0.66 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.85 | **0.43** | -0.02 | 0.95 | 0.88 |
| unsmoothed (h0) | 0.77 | 0.24 | 0.02 | 0.82 | 0.71 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.38 | 0.08 | -0.12 | 0.07 | 0.24 | -0.23 | -0.71 | -0.05 | -0.25 | 0.12 | 0.24 | 0.14 | 0.05 | -0.02 | 0.66 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.24 | 0.77 | -4.57% | 7.16% | 56.8% |
| 2 | -0.31 | 0.85 | -1.19% | 4.19% | 33.2% |
| 5 | -0.02 | 0.82 | -0.09% | 3.02% | 24.0% |
| 10 | 0.13 | 0.77 | 0.49% | 2.29% | 18.2% |
| 20 | 0.11 | 0.60 | 0.42% | 1.71% | 13.5% |
| 40 | -0.02 | 0.34 | -0.10% | 1.28% | 10.1% |
| 60 | -0.12 | 0.19 | -0.52% | 1.10% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.02 | 0.00 | -0.05 | -0.15 | -0.12 | -0.10 | -0.10 | -0.07 | -0.03 | 0.07 | 0.08 | 0.04 | -0.08 | -0.14 | -0.07 | -0.02 | -0.05 | -0.05 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.67 | -0.95 | 1.86 | -2.68 | 1.78 | 0.57 |
| 2013 | 0.39 | 1.87 | -1.22 | 1.53 | -3.63 | 0.70 | -0.77 |
| 2014 | 0.13 | -0.17 | -1.99 | -0.18 | -3.55 | -0.58 | -1.46 |
| 2015 | 0.27 | 0.36 | -1.29 | 0.64 | -2.40 | -0.38 | -1.17 |
| 2016 | 0.10 | 0.25 | -1.48 | 0.49 | -2.32 | 1.25 | 0.30 |
| 2017 | 0.55 | 1.18 | -1.13 | 1.01 | -3.06 | 1.22 | 0.01 |
| 2018 | 0.48 | 1.71 | -0.44 | 1.78 | -1.97 | 0.53 | -0.54 |
| 2019 | -0.30 | 0.03 | -1.74 | -0.81 | -3.88 | 1.85 | 0.84 |
| 2020 | 1.07 | 1.84 | 1.35 | 1.86 | 0.99 | 1.30 | 1.01 |
| 2021 | 0.04 | 0.61 | -0.32 | 0.20 | -1.38 | 1.02 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.85

- Top 1% of name-days: 70% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 3.25% against 3.25%).
- Against the market: long side 1.79% a year (Sharpe 0.85), short side 1.46% (Sharpe 0.81; positive = its names lagged the market); long share 55%. Raw: long 9.64%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.80% | 0.56 | 0.33 |
| mid | 43% | 1.39% | 0.94 | 0.34 |
| high | 33% | 1.06% | 0.70 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.037% | -1.2% | 2285 |
| ICPT@2004-01-02 | ICPT | -0.035% | -1.1% | 2014 |
| UNFI@2004-01-02 | UNFI | -0.030% | -0.9% | 2517 |
| CWEI@2004-01-02 |  | -0.029% | -0.9% | 1340 |
| X@2004-01-02 | X | -0.027% | -0.8% | 2517 |
| NX@2004-01-02 | NX | 0.026% | 0.8% | 2517 |
| CENX@2004-01-02 | CENX | 0.026% | 0.8% | 2078 |
| INSM@2004-01-02 | INSM | 0.025% | 0.8% | 2055 |
| MGNX@2013-10-10 | MGNX | 0.024% | 0.7% | 1742 |
| GCO@2004-01-02 | GCO | 0.024% | 0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00093 | 281.1% | -0.2626% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1626% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00117 | 134.8% | -0.1573% | -0.5% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00063 | 229.0% | -0.1442% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1407% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00124 | 95.1% | -0.1178% | -0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00123 | 95.2% | -0.1170% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 130.4% | 0.1101% | 0.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00098 | 109.7% | 0.1073% | 0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00086 | 124.5% | 0.1065% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.77

- Top 1% of name-days: 42% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.84% against 2.84%).
- Against the market: long side 1.18% a year (Sharpe 0.60), short side 1.67% (Sharpe 0.93; positive = its names lagged the market); long share 41%. Raw: long 9.03%, short -6.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.35% | 0.96 | 0.34 |
| mid | 33% | 0.95% | 0.65 | 0.34 |
| high | 19% | 0.55% | 0.39 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.048% | -1.7% | 2285 |
| ICPT@2004-01-02 | ICPT | -0.046% | -1.6% | 2013 |
| CWEI@2004-01-02 |  | -0.038% | -1.3% | 1336 |
| NAHC@2005-04-21 | HOLI | 0.029% | 1.0% | 2390 |
| GCO@2004-01-02 | GCO | 0.027% | 1.0% | 2517 |
| NX@2004-01-02 | NX | 0.024% | 0.9% | 2517 |
| WNC@2004-01-02 | WNC | 0.024% | 0.9% | 2517 |
| ZAGG@2009-11-10 | ZAGG | 0.024% | 0.9% | 1087 |
| CENX@2004-01-02 | CENX | 0.024% | 0.8% | 2078 |
| CAKE@2004-01-02 | CAKE | 0.023% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00078 | 281.1% | -0.2192% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00162 | 95.2% | -0.1547% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00113 | 134.8% | -0.1527% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00050 | 295.4% | 0.1489% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00070 | 193.5% | 0.1356% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1341% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00105 | 119.6% | 0.1257% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 130.4% | 0.1157% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00092 | 124.5% | 0.1146% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00100 | 109.7% | 0.1098% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.17 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **4,020**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
