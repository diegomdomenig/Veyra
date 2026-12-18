# r2_ps11_voltime_rev__1530

PS11 main on the 15:30 panel: day t (close t-1 -> 15:30, its 09:30-15:30 volume on the clock) then t-1, t-2, ....

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.44 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.91 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.75 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.20 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 17.9% |
| cost-model cost a year | 5.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.76% / 1.30% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.65 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.81 | 0.54 |
| residual Sharpe after momentum and reversal | 0.44 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.67 |
| rank IC x 100 | 0.28 | 0.37 |
| IC t-stat | 1.75 | 1.84 |
| P&L t-stat, gross, unsmoothed | 2.20 | 1.64 |
| Sharpe, gross, best-net half-life | 0.80 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.65 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.88 | **0.44** | -0.02 | 0.94 | 0.87 |
| unsmoothed (h0) | 0.81 | 0.25 | 0.02 | 0.82 | 0.72 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.37 | 0.08 | -0.12 | 0.07 | 0.27 | -0.23 | -0.70 | -0.04 | -0.28 | 0.13 | 0.25 | 0.14 | 0.16 | -0.00 | 0.65 | -1.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.23 | 0.81 | -4.45% | 7.13% | 56.6% |
| 2 | -0.28 | 0.88 | -1.05% | 4.13% | 32.8% |
| 5 | 0.00 | 0.84 | 0.00% | 2.98% | 23.7% |
| 10 | 0.14 | 0.80 | 0.55% | 2.26% | 17.9% |
| 20 | 0.12 | 0.61 | 0.46% | 1.68% | 13.3% |
| 40 | -0.01 | 0.36 | -0.04% | 1.25% | 10.0% |
| 60 | -0.10 | 0.21 | -0.42% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.02 | 0.00 | -0.05 | -0.15 | -0.13 | -0.10 | -0.10 | -0.07 | -0.02 | 0.07 | 0.08 | 0.03 | -0.08 | -0.14 | -0.08 | -0.02 | -0.04 | -0.05 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.71 | -0.88 | 1.83 | -2.71 | 1.94 | 0.73 |
| 2013 | 0.36 | 2.00 | -1.05 | 1.64 | -3.53 | 0.69 | -0.76 |
| 2014 | 0.10 | -0.08 | -1.90 | -0.13 | -3.50 | -0.43 | -1.31 |
| 2015 | 0.25 | 0.33 | -1.27 | 0.62 | -2.38 | -0.51 | -1.28 |
| 2016 | 0.07 | 0.25 | -1.45 | 0.45 | -2.33 | 1.32 | 0.39 |
| 2017 | 0.55 | 1.31 | -0.98 | 1.19 | -2.89 | 1.31 | 0.10 |
| 2018 | 0.47 | 1.66 | -0.47 | 1.71 | -1.99 | 0.56 | -0.52 |
| 2019 | -0.30 | 0.07 | -1.68 | -0.86 | -3.91 | 1.96 | 0.95 |
| 2020 | 1.11 | 1.88 | 1.39 | 1.95 | 1.07 | 1.29 | 1.01 |
| 2021 | 0.04 | 0.65 | -0.29 | 0.25 | -1.37 | 0.97 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.88

- Top 1% of name-days: 71% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 3.31% against 3.33%).
- Against the market: long side 1.87% a year (Sharpe 0.88), short side 1.46% (Sharpe 0.84; positive = its names lagged the market); long share 56%. Raw: long 9.74%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.77% | 0.55 | 0.33 |
| mid | 43% | 1.44% | 0.97 | 0.34 |
| high | 34% | 1.13% | 0.75 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | -0.030% | -0.9% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.030% | -0.9% | 2014 |
| CWEI@2004-01-02 |  | -0.029% | -0.9% | 1340 |
| NX@2008-04-24 | NX | 0.028% | 0.8% | 2517 |
| GME@2004-01-02 | GME | -0.027% | -0.8% | 2285 |
| X@2004-01-02 | X | -0.026% | -0.8% | 2517 |
| INSM@2004-01-02 | INSM | 0.026% | 0.8% | 2055 |
| GCO@2004-01-02 | GCO | 0.025% | 0.8% | 2517 |
| CENX@2004-01-02 | CENX | 0.025% | 0.8% | 1972 |
| SUPN@2012-05-01 | SUPN | 0.025% | 0.7% | 1638 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00075 | 281.1% | -0.2116% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00096 | 171.6% | 0.1640% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00101 | 145.0% | 0.1468% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00127 | 95.1% | -0.1209% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00094 | 124.5% | 0.1172% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00107 | 109.7% | 0.1172% | 0.4% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00134 | 78.6% | -0.1056% | -0.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00065 | 151.2% | -0.0990% | -0.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00075 | 130.4% | 0.0977% | 0.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00099 | 97.6% | 0.0971% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.81

- Top 1% of name-days: 47% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.92% against 2.93%).
- Against the market: long side 1.29% a year (Sharpe 0.65), short side 1.63% (Sharpe 0.95; positive = its names lagged the market); long share 44%. Raw: long 9.18%, short -6.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.29% | 0.95 | 0.33 |
| mid | 34% | 1.00% | 0.68 | 0.34 |
| high | 22% | 0.64% | 0.45 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.041% | -1.4% | 2285 |
| CWEI@2004-01-02 |  | -0.040% | -1.4% | 1336 |
| ICPT@2012-10-11 | ICPT | -0.037% | -1.3% | 2013 |
| GCO@2004-01-02 | GCO | 0.029% | 1.0% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.028% | 1.0% | 2390 |
| ZAGG@2009-11-10 | ZAGG | 0.026% | 0.9% | 1087 |
| NX@2008-04-24 | NX | 0.026% | 0.9% | 2517 |
| CENX@2004-01-02 | CENX | 0.024% | 0.8% | 1972 |
| WNC@2004-01-02 | WNC | 0.023% | 0.8% | 2517 |
| KOP@2006-02-01 | KOP | 0.023% | 0.8% | 2501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00051 | 295.4% | 0.1512% | 0.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00053 | 281.1% | -0.1494% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1348% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1243% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00099 | 124.5% | 0.1236% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00107 | 109.7% | 0.1176% | 0.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00106 | 103.9% | -0.1104% | -0.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00121 | 89.7% | -0.1081% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00078 | 130.4% | 0.1021% | 0.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00105 | 95.2% | -0.0997% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.19 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **7,058**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
