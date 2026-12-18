# r2_ps11_voltime_rev__1530_sqrt

__1530 with the clock on q**0.5: half way between sessions and volume (PA3's best weight was half strength).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.41 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.90 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 1.90 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 1.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.22 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 17.8% |
| cost-model cost a year | 5.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.79% / 1.30% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.65 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.83 | 0.57 |
| residual Sharpe after momentum and reversal | 0.41 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.67 |
| rank IC x 100 | 0.31 | 0.41 |
| IC t-stat | 1.90 | 2.02 |
| P&L t-stat, gross, unsmoothed | 2.22 | 1.70 |
| Sharpe, gross, best-net half-life | 0.79 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.65 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.87 | **0.41** | -0.02 | 0.98 | 0.89 |
| unsmoothed (h0) | 0.83 | 0.28 | 0.02 | 0.87 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.37 | 0.06 | -0.11 | 0.07 | 0.27 | -0.23 | -0.70 | -0.03 | -0.28 | 0.13 | 0.25 | 0.15 | 0.17 | -0.01 | 0.65 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | 0.83 | -4.11% | 6.96% | 55.2% |
| 2 | -0.26 | 0.87 | -0.99% | 4.09% | 32.5% |
| 5 | 0.01 | 0.83 | 0.05% | 2.96% | 23.5% |
| 10 | 0.15 | 0.79 | 0.60% | 2.24% | 17.8% |
| 20 | 0.12 | 0.60 | 0.48% | 1.67% | 13.3% |
| 40 | -0.02 | 0.33 | -0.09% | 1.26% | 10.0% |
| 60 | -0.11 | 0.19 | -0.51% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.03 | 0.02 | -0.03 | -0.11 | -0.13 | -0.12 | -0.09 | -0.04 | 0.01 | 0.07 | 0.08 | 0.02 | -0.07 | -0.11 | -0.06 | -0.02 | -0.03 | -0.06 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 1.74 | -0.77 | 1.90 | -2.45 | 2.04 | 0.89 |
| 2013 | 0.47 | 1.83 | -1.13 | 1.58 | -3.37 | 0.56 | -0.83 |
| 2014 | 0.13 | -0.14 | -1.87 | -0.22 | -3.38 | -0.51 | -1.35 |
| 2015 | 0.27 | 0.28 | -1.28 | 0.75 | -2.10 | -0.56 | -1.31 |
| 2016 | 0.06 | 0.18 | -1.49 | 0.49 | -2.20 | 1.29 | 0.39 |
| 2017 | 0.53 | 1.09 | -1.11 | 0.70 | -3.06 | 1.17 | 0.02 |
| 2018 | 0.52 | 1.71 | -0.37 | 1.86 | -1.65 | 0.57 | -0.48 |
| 2019 | -0.38 | 0.02 | -1.69 | -0.84 | -3.79 | 1.85 | 0.87 |
| 2020 | 1.15 | 1.88 | 1.40 | 2.01 | 1.17 | 1.29 | 1.01 |
| 2021 | 0.10 | 0.77 | -0.13 | 0.37 | -1.14 | 1.09 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.87

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 3.36% against 3.34%).
- Against the market: long side 1.88% a year (Sharpe 0.89), short side 1.46% (Sharpe 0.80; positive = its names lagged the market); long share 56%. Raw: long 9.76%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.83% | 0.59 | 0.33 |
| mid | 42% | 1.41% | 0.92 | 0.34 |
| high | 33% | 1.11% | 0.71 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.037% | -1.1% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.031% | -0.9% | 2014 |
| UNFI@2004-01-02 | UNFI | -0.030% | -0.9% | 2517 |
| CWEI@2004-01-02 |  | -0.030% | -0.9% | 1340 |
| NX@2008-04-24 | NX | 0.027% | 0.8% | 2517 |
| GCO@2004-01-02 | GCO | 0.027% | 0.8% | 2517 |
| X@2004-01-02 | X | -0.026% | -0.8% | 2517 |
| INSM@2004-01-02 | INSM | 0.026% | 0.8% | 2055 |
| CHRS@2014-11-06 | CHRS | 0.024% | 0.7% | 1491 |
| MGNX@2013-10-10 | MGNX | 0.023% | 0.7% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00087 | 281.1% | -0.2450% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00114 | 134.8% | -0.1539% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00087 | 171.6% | 0.1496% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1477% | 0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00089 | 140.1% | 0.1250% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00110 | 112.4% | -0.1232% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00123 | 95.1% | -0.1169% | -0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00106 | 109.7% | 0.1158% | 0.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00121 | 95.2% | -0.1148% | -0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00089 | 124.5% | 0.1102% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: 41% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 3.12% against 3.10%).
- Against the market: long side 1.45% a year (Sharpe 0.72), short side 1.65% (Sharpe 0.91; positive = its names lagged the market); long share 47%. Raw: long 9.33%, short -6.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.43% | 1.03 | 0.33 |
| mid | 33% | 1.04% | 0.68 | 0.34 |
| high | 20% | 0.63% | 0.43 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.048% | -1.5% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.044% | -1.4% | 2013 |
| CWEI@2004-01-02 |  | -0.036% | -1.2% | 1336 |
| GCO@2004-01-02 | GCO | 0.033% | 1.1% | 2517 |
| KOP@2006-02-01 | KOP | 0.028% | 0.9% | 2501 |
| HOLI@2008-08-01 | HOLI | 0.027% | 0.9% | 2390 |
| NX@2008-04-24 | NX | 0.027% | 0.9% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.025% | 0.8% | 2517 |
| W@2014-10-02 | W | -0.023% | -0.7% | 1574 |
| ZAGG@2009-11-10 | ZAGG | 0.023% | 0.7% | 1087 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00067 | 281.1% | -0.1869% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00116 | 134.8% | -0.1561% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00163 | 95.2% | -0.1552% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00050 | 295.4% | 0.1467% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00092 | 145.0% | 0.1329% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00116 | 109.7% | 0.1276% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00106 | 119.6% | 0.1267% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00094 | 124.5% | 0.1168% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00059 | 193.5% | 0.1136% | 0.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00117 | 89.7% | -0.1047% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.20 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **7,996**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
