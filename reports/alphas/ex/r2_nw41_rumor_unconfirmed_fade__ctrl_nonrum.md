# r2_nw41_rumor_unconfirmed_fade__ctrl_nonrum

Control: as ctrl_pop on names without a rumour article on k.

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.41 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.59 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.54 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 28% |
| event IC (scored names only), mean / t-stat | -0.0072 / -3.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.68 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 7.8% |
| cost-model cost a year | 2.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / -0.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.53 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.62 | 0.41 |
| residual Sharpe after momentum and reversal | 0.41 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.45 |
| rank IC x 100 | 0.11 | 0.14 |
| IC t-stat | 1.54 | 1.52 |
| P&L t-stat, gross, unsmoothed | 1.68 | 1.25 |
| Sharpe, gross, best-net half-life | 0.53 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | 0.05 |
| best-net half-life | 20 | 20 |
| style R² | 0.36 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.66 | **0.41** | -0.06 | 0.18 | 0.25 |
| unsmoothed (h0) | 0.62 | 0.08 | 0.00 | 0.34 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.17 | 0.20 | -0.15 | 0.04 | 0.36 | -0.24 | -0.27 | -0.05 | -0.35 | 0.15 | 0.14 | 0.03 | 0.05 | 0.01 | 0.36 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.48 | 0.62 | -2.61% | 3.46% | 27.5% |
| 2 | -0.78 | 0.63 | -1.30% | 2.10% | 16.7% |
| 5 | -0.57 | 0.64 | -0.88% | 1.62% | 12.9% |
| 10 | -0.39 | 0.66 | -0.57% | 1.28% | 10.2% |
| 20 | -0.32 | 0.53 | -0.47% | 0.98% | 7.8% |
| 40 | -0.37 | 0.28 | -0.57% | 0.75% | 5.9% |
| 60 | -0.41 | 0.16 | -0.64% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.09 | 0.08 | 0.09 | 0.05 | 0.02 | 0.03 | -0.00 | 0.01 | 0.04 | 0.03 | 0.03 | 0.01 | -0.00 | 0.05 | 0.04 | 0.04 | -0.01 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.95 | -0.44 | 1.29 | -2.30 | 0.70 | -0.30 |
| 2013 | 0.21 | -1.60 | -3.17 | 0.34 | -3.47 | -1.21 | -2.37 |
| 2014 | 0.24 | -0.13 | -1.50 | 0.40 | -2.56 | -0.19 | -1.19 |
| 2015 | -0.09 | -0.47 | -1.61 | -0.20 | -3.23 | -0.29 | -1.13 |
| 2016 | 0.44 | 1.72 | 0.44 | 0.59 | -2.75 | 1.60 | 0.56 |
| 2017 | 0.33 | -0.32 | -1.72 | -0.02 | -3.22 | -0.37 | -1.39 |
| 2018 | -0.03 | 0.46 | -0.80 | 0.98 | -2.32 | 0.22 | -0.71 |
| 2019 | 0.00 | 2.72 | 1.41 | 1.09 | -2.02 | 2.28 | 1.30 |
| 2020 | 0.18 | 1.28 | 0.64 | 1.27 | 0.06 | 1.30 | 0.67 |
| 2021 | -0.30 | 0.95 | 0.09 | 0.43 | -1.45 | 0.57 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.66

- Top 1% of name-days: 69% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 0.87% against 0.96%).
- Against the market: long side 1.01% a year (Sharpe 1.06), short side -0.02% (Sharpe -0.01; positive = its names lagged the market); long share 102%. Raw: long 8.84%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.02 | 0.32 |
| mid | 61% | 0.58% | 0.74 | 0.33 |
| high | 38% | 0.36% | 0.45 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CMA@2004-01-02 | CMA | -0.033% | -3.5% | 2517 |
| AVII@2004-01-02 | SRPT | 0.028% | 2.9% | 2328 |
| SGMO@2004-01-02 | SGMO | 0.026% | 2.7% | 1890 |
| QDEL@2004-01-02 | QDEL | -0.026% | -2.7% | 2517 |
| LE@2014-04-07 | LE | 0.026% | 2.7% | 1701 |
| GME@2004-01-02 | GME | 0.025% | 2.7% | 2285 |
| CLR@2007-05-15 | CLR | -0.025% | -2.6% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.024% | 2.5% | 1595 |
| SIVB@2004-01-02 | SIVB | -0.024% | -2.5% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.023% | 2.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00162 | 146.0% | -0.2364% | -2.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00086 | 172.2% | -0.1477% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00072 | 199.7% | 0.1432% | 1.5% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00192 | -68.8% | 0.1318% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00054 | 230.9% | 0.1240% | 1.3% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | -0.00466 | 26.0% | -0.1211% | -1.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00042 | 281.1% | 0.1188% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00040 | 295.4% | 0.1184% | 1.2% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | -0.00182 | 62.4% | -0.1132% | -1.2% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00152 | -72.0% | 0.1097% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.62

- Top 1% of name-days: -9% of the gross P&L (13% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.05% against 1.10%).
- Against the market: long side 1.00% a year (Sharpe 1.07), short side 0.13% (Sharpe 0.09; positive = its names lagged the market); long share 89%. Raw: long 8.84%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.25% | 0.32 | 0.32 |
| mid | 47% | 0.51% | 0.57 | 0.33 |
| high | 31% | 0.34% | 0.41 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | 0.038% | 3.5% | 2391 |
| TLRY@2018-07-19 | TLRY | 0.035% | 3.2% | 588 |
| MWK@2019-06-12 | ATER | -0.029% | -2.6% | 169 |
| UNT@2004-01-02 | UNT | 0.028% | 2.6% | 1929 |
| SGMO@2004-01-02 | SGMO | 0.028% | 2.5% | 1890 |
| SOLR@2008-07-24 |  | 0.028% | 2.5% | 506 |
| AMC@2013-12-18 | AMC | -0.026% | -2.4% | 1491 |
| OMER@2009-10-08 | OMER | 0.026% | 2.3% | 1742 |
| CCXI@2012-02-08 | CCXI | 0.025% | 2.3% | 483 |
| PRTA@2012-12-21 | PRTA | 0.025% | 2.3% | 1911 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00154 | 134.8% | -0.2079% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 230.9% | 0.1781% | 1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00170 | 95.2% | -0.1620% | -1.5% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00259 | -55.0% | 0.1422% | 1.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00152 | 92.6% | -0.1408% | -1.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00162 | 85.3% | -0.1379% | -1.3% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00185 | -68.8% | 0.1275% | 1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00100 | 121.7% | -0.1213% | -1.1% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.00238 | -49.7% | 0.1183% | 1.1% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00191 | -61.9% | 0.1180% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.02 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **79,865**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
