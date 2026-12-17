# r2_ps11_voltime_rev__1530

PS11 main on the 15:30 panel: day t (close t-1 -> 15:30, its 09:30-15:30 volume on the clock) then t-1, t-2, ....

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.49 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.89 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.83 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 1.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.22 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 17.9% |
| cost-model cost a year | 5.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.75% / 1.28% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.65 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.81 | 0.56 |
| residual Sharpe after momentum and reversal | 0.49 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.67 |
| rank IC x 100 | 0.29 | 0.39 |
| IC t-stat | 1.83 | 1.94 |
| P&L t-stat, gross, unsmoothed | 2.22 | 1.68 |
| Sharpe, gross, best-net half-life | 0.78 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.65 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.87 | **0.49** | -0.02 | 0.95 | 0.88 |
| unsmoothed (h0) | 0.81 | 0.31 | 0.02 | 0.83 | 0.72 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.08 | -0.12 | 0.07 | 0.25 | -0.24 | -0.71 | -0.05 | -0.25 | 0.12 | 0.24 | 0.14 | 0.05 | -0.02 | 0.65 | -1.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.21 | 0.81 | -4.42% | 7.13% | 56.6% |
| 2 | -0.29 | 0.87 | -1.09% | 4.13% | 32.8% |
| 5 | -0.01 | 0.83 | -0.04% | 2.98% | 23.7% |
| 10 | 0.13 | 0.78 | 0.52% | 2.26% | 17.9% |
| 20 | 0.12 | 0.61 | 0.46% | 1.68% | 13.3% |
| 40 | -0.01 | 0.36 | -0.04% | 1.26% | 10.0% |
| 60 | -0.10 | 0.21 | -0.43% | 1.08% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.02 | -0.00 | -0.06 | -0.16 | -0.13 | -0.11 | -0.10 | -0.08 | -0.03 | 0.06 | 0.08 | 0.03 | -0.09 | -0.15 | -0.08 | -0.03 | -0.05 | -0.06 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 1.67 | -0.93 | 1.92 | -2.59 | 1.75 | 0.55 |
| 2013 | 0.41 | 1.99 | -1.07 | 1.72 | -3.45 | 0.74 | -0.71 |
| 2014 | 0.12 | -0.10 | -1.91 | -0.07 | -3.44 | -0.50 | -1.38 |
| 2015 | 0.26 | 0.34 | -1.28 | 0.63 | -2.38 | -0.42 | -1.20 |
| 2016 | 0.11 | 0.29 | -1.42 | 0.50 | -2.29 | 1.31 | 0.37 |
| 2017 | 0.56 | 1.27 | -1.02 | 1.16 | -2.93 | 1.27 | 0.06 |
| 2018 | 0.46 | 1.63 | -0.50 | 1.68 | -2.05 | 0.51 | -0.55 |
| 2019 | -0.30 | 0.06 | -1.70 | -0.83 | -3.89 | 1.89 | 0.89 |
| 2020 | 1.10 | 1.86 | 1.37 | 1.92 | 1.05 | 1.28 | 1.00 |
| 2021 | 0.05 | 0.63 | -0.30 | 0.22 | -1.38 | 1.02 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.87

- Top 1% of name-days: 72% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 3.28% against 3.30%).
- Against the market: long side 1.83% a year (Sharpe 0.86), short side 1.46% (Sharpe 0.84; positive = its names lagged the market); long share 56%. Raw: long 9.68%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.81% | 0.56 | 0.34 |
| mid | 43% | 1.41% | 0.97 | 0.34 |
| high | 33% | 1.08% | 0.73 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | -0.030% | -0.9% | 2517 |
| ICPT@2004-01-02 | ICPT | -0.029% | -0.9% | 2014 |
| CWEI@2004-01-02 |  | -0.029% | -0.9% | 1340 |
| NX@2004-01-02 | NX | 0.028% | 0.8% | 2517 |
| CENX@2004-01-02 | CENX | 0.027% | 0.8% | 2078 |
| GME@2004-01-02 | GME | -0.027% | -0.8% | 2285 |
| X@2004-01-02 | X | -0.026% | -0.8% | 2517 |
| INSM@2004-01-02 | INSM | 0.026% | 0.8% | 2055 |
| GCO@2004-01-02 | GCO | 0.025% | 0.8% | 2517 |
| SUPN@2012-05-01 | SUPN | 0.025% | 0.8% | 1638 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00075 | 281.1% | -0.2114% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00096 | 171.6% | 0.1646% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1438% | 0.4% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00057 | 229.0% | -0.1310% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00125 | 95.1% | -0.1188% | -0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00107 | 109.7% | 0.1178% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00093 | 124.5% | 0.1152% | 0.3% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00131 | 78.6% | -0.1031% | -0.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00099 | 97.6% | 0.0967% | 0.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00074 | 130.4% | 0.0965% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.81

- Top 1% of name-days: 46% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.95% against 2.96%).
- Against the market: long side 1.28% a year (Sharpe 0.64), short side 1.68% (Sharpe 0.97; positive = its names lagged the market); long share 43%. Raw: long 9.14%, short -6.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.38% | 0.98 | 0.34 |
| mid | 33% | 0.98% | 0.68 | 0.34 |
| high | 20% | 0.60% | 0.43 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.040% | -1.3% | 2285 |
| CWEI@2004-01-02 |  | -0.039% | -1.3% | 1336 |
| ICPT@2004-01-02 | ICPT | -0.037% | -1.2% | 2013 |
| GCO@2004-01-02 | GCO | 0.029% | 1.0% | 2517 |
| NAHC@2005-04-21 | HOLI | 0.028% | 0.9% | 2390 |
| NX@2004-01-02 | NX | 0.026% | 0.9% | 2517 |
| CENX@2004-01-02 | CENX | 0.025% | 0.9% | 2078 |
| ZAGG@2009-11-10 | ZAGG | 0.024% | 0.8% | 1087 |
| WNC@2004-01-02 | WNC | 0.023% | 0.8% | 2517 |
| KOP@2006-02-01 | KOP | 0.022% | 0.7% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00054 | 281.1% | -0.1522% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00051 | 295.4% | 0.1503% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00091 | 145.0% | 0.1324% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1236% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00098 | 124.5% | 0.1215% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00107 | 109.7% | 0.1171% | 0.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00118 | 89.7% | -0.1062% | -0.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00099 | 103.9% | -0.1033% | -0.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 130.4% | 0.1002% | 0.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00105 | 95.2% | -0.0999% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.17 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **3,880**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
