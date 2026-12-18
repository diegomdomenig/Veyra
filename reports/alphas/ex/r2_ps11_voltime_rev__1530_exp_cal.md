# r2_ps11_voltime_rev__1530_exp_cal

Calendar control for __1530_exp: each day weighted 0.5**(sessions since / 3).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.46 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.93 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.21 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 2.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.20 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 1.22% |
| daily turnover | 13.8% |
| cost-model cost a year | 4.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.77% / 1.43% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.62 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.83 | 0.52 |
| residual Sharpe after momentum and reversal | 0.46 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.66 |
| rank IC x 100 | 0.40 | 0.47 |
| IC t-stat | 2.21 | 2.20 |
| P&L t-stat, gross, unsmoothed | 2.20 | 1.56 |
| Sharpe, gross, best-net half-life | 0.81 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.15 |
| best-net half-life | 10 | 10 |
| style R² | 0.62 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.88 | **0.46** | -0.05 | 0.99 | 0.82 |
| unsmoothed (h0) | 0.83 | 0.32 | 0.00 | 0.91 | 0.70 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.04 | -0.11 | 0.07 | 0.26 | -0.27 | -0.64 | -0.04 | -0.31 | 0.16 | 0.27 | 0.17 | 0.19 | -0.02 | 0.62 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | 0.83 | -4.13% | 7.24% | 57.5% |
| 2 | -0.02 | 0.88 | -0.06% | 3.42% | 27.1% |
| 5 | 0.22 | 0.86 | 0.87% | 2.33% | 18.5% |
| 10 | 0.31 | 0.81 | 1.22% | 1.73% | 13.8% |
| 20 | 0.21 | 0.59 | 0.87% | 1.30% | 10.3% |
| 40 | 0.02 | 0.30 | 0.09% | 0.99% | 7.8% |
| 60 | -0.09 | 0.15 | -0.41% | 0.86% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.06 | 0.06 | 0.01 | -0.10 | -0.05 | -0.01 | -0.01 | -0.05 | -0.05 | 0.06 | 0.12 | 0.08 | -0.01 | -0.12 | -0.08 | -0.02 | -0.03 | -0.06 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 2.06 | 0.05 | 1.73 | -2.50 | 2.27 | 1.41 |
| 2013 | 0.22 | 1.01 | -1.30 | 0.89 | -3.93 | 0.08 | -0.96 |
| 2014 | 0.31 | -0.28 | -1.63 | -0.23 | -3.05 | -0.68 | -1.32 |
| 2015 | 0.26 | -0.03 | -1.28 | 0.37 | -2.34 | -0.62 | -1.21 |
| 2016 | 0.54 | 0.99 | -0.37 | 1.27 | -1.33 | 1.74 | 1.04 |
| 2017 | 0.78 | 1.27 | -0.51 | 1.21 | -2.60 | 1.02 | 0.15 |
| 2018 | 0.50 | 1.59 | -0.13 | 2.04 | -1.45 | 0.33 | -0.47 |
| 2019 | -0.10 | 0.26 | -1.16 | -0.53 | -3.36 | 1.90 | 1.15 |
| 2020 | 1.20 | 1.92 | 1.53 | 1.90 | 1.09 | 1.39 | 1.16 |
| 2021 | 0.08 | 0.64 | -0.09 | 0.27 | -1.21 | 1.11 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.88

- Top 1% of name-days: 60% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 3.69% against 3.60%).
- Against the market: long side 1.96% a year (Sharpe 0.89), short side 1.64% (Sharpe 0.83; positive = its names lagged the market); long share 54%. Raw: long 9.84%, short -6.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 1.09% | 0.78 | 0.33 |
| mid | 39% | 1.42% | 0.90 | 0.34 |
| high | 30% | 1.10% | 0.64 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.045% | -1.2% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.033% | -0.9% | 2014 |
| INSM@2004-01-02 | INSM | 0.032% | 0.9% | 2055 |
| GCO@2004-01-02 | GCO | 0.029% | 0.8% | 2517 |
| CWEI@2004-01-02 |  | -0.029% | -0.8% | 1340 |
| OSTK@2004-01-02 | OSTK | -0.029% | -0.8% | 2181 |
| AMC@2013-12-18 | AMC | -0.027% | -0.8% | 1491 |
| IPOA@2017-09-29 | SPCE | -0.027% | -0.7% | 545 |
| VECO@2004-01-02 | VECO | 0.025% | 0.7% | 2517 |
| PCR@2004-01-02 | TPC | 0.024% | 0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00107 | 281.1% | -0.2995% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00141 | 134.8% | -0.1896% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00170 | 95.2% | -0.1623% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00114 | 130.4% | 0.1484% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00075 | 193.5% | -0.1453% | -0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1449% | 0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00101 | 140.1% | 0.1422% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00126 | 112.4% | -0.1417% | -0.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00154 | 87.0% | 0.1344% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1343% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: 35% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 3.45% against 3.36%).
- Against the market: long side 1.44% a year (Sharpe 0.67), short side 1.92% (Sharpe 0.97; positive = its names lagged the market); long share 43%. Raw: long 9.33%, short -5.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 1.81% | 1.25 | 0.33 |
| mid | 31% | 1.05% | 0.65 | 0.34 |
| high | 15% | 0.50% | 0.31 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.055% | -1.6% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.039% | -1.2% | 2013 |
| CWEI@2004-01-02 |  | -0.034% | -1.0% | 1336 |
| GCO@2004-01-02 | GCO | 0.033% | 1.0% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.029% | -0.9% | 545 |
| KOP@2006-02-01 | KOP | 0.028% | 0.8% | 2501 |
| STRP@2013-08-01 |  | -0.028% | -0.8% | 564 |
| AMC@2013-12-18 | AMC | -0.028% | -0.8% | 1491 |
| OSTK@2004-01-02 | OSTK | -0.026% | -0.8% | 2180 |
| ZAGG@2009-11-10 | ZAGG | 0.026% | 0.8% | 1087 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00091 | 281.1% | -0.2548% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00183 | 95.2% | -0.1747% | -0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00073 | 230.9% | -0.1696% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00057 | 295.4% | 0.1680% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00123 | 134.8% | -0.1662% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1435% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1243% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 130.4% | 0.1221% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00094 | 124.5% | 0.1170% | 0.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00073 | 151.2% | -0.1102% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.23 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **7,282**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
