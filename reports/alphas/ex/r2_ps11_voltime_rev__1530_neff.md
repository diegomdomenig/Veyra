# r2_ps11_voltime_rev__1530_neff

__1530 over sigma*sqrt(sessions spanned) instead of sigma*sqrt m: a calendar z of the volume-clock move.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.38 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.89 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 1.73 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.11 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 18.1% |
| cost-model cost a year | 5.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.76% / 1.29% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.64 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.77 | 0.51 |
| residual Sharpe after momentum and reversal | 0.38 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.66 |
| rank IC x 100 | 0.28 | 0.36 |
| IC t-stat | 1.73 | 1.85 |
| P&L t-stat, gross, unsmoothed | 2.11 | 1.57 |
| Sharpe, gross, best-net half-life | 0.79 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.05 |
| best-net half-life | 10 | 10 |
| style R² | 0.66 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.86 | **0.38** | -0.01 | 0.95 | 0.87 |
| unsmoothed (h0) | 0.77 | 0.19 | 0.02 | 0.82 | 0.70 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.07 | -0.11 | 0.08 | 0.27 | -0.22 | -0.71 | -0.03 | -0.28 | 0.13 | 0.25 | 0.15 | 0.16 | -0.00 | 0.66 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.26 | 0.77 | -4.61% | 7.16% | 56.8% |
| 2 | -0.31 | 0.86 | -1.16% | 4.18% | 33.2% |
| 5 | -0.01 | 0.83 | -0.05% | 3.02% | 24.0% |
| 10 | 0.13 | 0.79 | 0.51% | 2.29% | 18.1% |
| 20 | 0.11 | 0.60 | 0.42% | 1.70% | 13.5% |
| 40 | -0.03 | 0.34 | -0.12% | 1.28% | 10.1% |
| 60 | -0.12 | 0.19 | -0.52% | 1.09% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.02 | 0.01 | -0.04 | -0.15 | -0.12 | -0.09 | -0.09 | -0.06 | -0.02 | 0.07 | 0.09 | 0.04 | -0.07 | -0.13 | -0.07 | -0.02 | -0.04 | -0.04 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 1.70 | -0.93 | 1.75 | -2.82 | 1.95 | 0.75 |
| 2013 | 0.35 | 1.90 | -1.18 | 1.45 | -3.68 | 0.66 | -0.80 |
| 2014 | 0.11 | -0.16 | -1.99 | -0.26 | -3.63 | -0.52 | -1.40 |
| 2015 | 0.26 | 0.34 | -1.29 | 0.64 | -2.40 | -0.47 | -1.25 |
| 2016 | 0.07 | 0.22 | -1.50 | 0.45 | -2.35 | 1.27 | 0.32 |
| 2017 | 0.53 | 1.21 | -1.10 | 1.03 | -3.03 | 1.26 | 0.05 |
| 2018 | 0.50 | 1.73 | -0.42 | 1.82 | -1.91 | 0.57 | -0.52 |
| 2019 | -0.30 | 0.05 | -1.72 | -0.86 | -3.90 | 1.91 | 0.91 |
| 2020 | 1.07 | 1.87 | 1.37 | 1.89 | 1.01 | 1.31 | 1.02 |
| 2021 | 0.04 | 0.63 | -0.31 | 0.22 | -1.37 | 0.97 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.86

- Top 1% of name-days: 70% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 3.28% against 3.27%).
- Against the market: long side 1.82% a year (Sharpe 0.86), short side 1.45% (Sharpe 0.82; positive = its names lagged the market); long share 56%. Raw: long 9.69%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.76% | 0.55 | 0.33 |
| mid | 43% | 1.41% | 0.94 | 0.34 |
| high | 34% | 1.10% | 0.72 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.038% | -1.2% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.035% | -1.1% | 2014 |
| UNFI@2004-01-02 | UNFI | -0.030% | -0.9% | 2517 |
| CWEI@2004-01-02 |  | -0.029% | -0.9% | 1340 |
| X@2004-01-02 | X | -0.027% | -0.8% | 2517 |
| NX@2008-04-24 | NX | 0.026% | 0.8% | 2517 |
| INSM@2004-01-02 | INSM | 0.026% | 0.8% | 2055 |
| MGNX@2013-10-10 | MGNX | 0.024% | 0.7% | 1742 |
| GCO@2004-01-02 | GCO | 0.024% | 0.7% | 2517 |
| SUPN@2012-05-01 | SUPN | 0.024% | 0.7% | 1638 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00095 | 281.1% | -0.2664% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00094 | 171.6% | 0.1619% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00115 | 134.8% | -0.1549% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1436% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00126 | 95.1% | -0.1199% | -0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00121 | 95.2% | -0.1152% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 130.4% | 0.1108% | 0.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00098 | 112.4% | -0.1098% | -0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00087 | 124.5% | 0.1086% | 0.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00097 | 109.7% | 0.1069% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.77

- Top 1% of name-days: 42% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.82% against 2.80%).
- Against the market: long side 1.19% a year (Sharpe 0.60), short side 1.62% (Sharpe 0.91; positive = its names lagged the market); long share 42%. Raw: long 9.07%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.25% | 0.92 | 0.33 |
| mid | 34% | 0.96% | 0.65 | 0.34 |
| high | 21% | 0.59% | 0.41 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.049% | -1.7% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.047% | -1.7% | 2013 |
| CWEI@2004-01-02 |  | -0.039% | -1.4% | 1336 |
| HOLI@2008-08-01 | HOLI | 0.029% | 1.0% | 2390 |
| GCO@2004-01-02 | GCO | 0.027% | 1.0% | 2517 |
| ZAGG@2009-11-10 | ZAGG | 0.026% | 0.9% | 1087 |
| NX@2008-04-24 | NX | 0.024% | 0.9% | 2517 |
| WNC@2004-01-02 | WNC | 0.024% | 0.9% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.023% | 0.8% | 2517 |
| KOP@2006-02-01 | KOP | 0.023% | 0.8% | 2501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00078 | 281.1% | -0.2193% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00163 | 95.2% | -0.1554% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00113 | 134.8% | -0.1519% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00050 | 295.4% | 0.1481% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1359% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00070 | 193.5% | 0.1349% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00105 | 119.6% | 0.1256% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 130.4% | 0.1170% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00094 | 124.5% | 0.1169% | 0.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00110 | 103.9% | -0.1139% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.19 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **7,856**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
