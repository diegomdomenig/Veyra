# r2_pa25_cluster_rel_rev__sum5_p10

(b) against the top 10 residual-correlation peers (the rx_stat_pcpeer peer list at 5 sessions).

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.61 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.96 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 82% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.06 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 13.3% |
| cost-model cost a year | 4.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / 0.79% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.73 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.73 |
| residual Sharpe after momentum and reversal | 0.61 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.75 |
| rank IC x 100 | 0.01 | 0.01 |
| IC t-stat | 0.06 | 0.06 |
| P&L t-stat, gross, unsmoothed | 2.02 | 1.74 |
| Sharpe, gross, best-net half-life | 0.64 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.07 |
| best-net half-life | 20 | 20 |
| style R² | 0.61 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.91 | **0.61** | -0.12 | 0.62 | 0.67 |
| unsmoothed (h0) | 0.88 | 0.51 | -0.00 | 0.74 | 0.94 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.37 | -0.00 | -0.12 | 0.07 | 0.24 | -0.46 | -0.48 | -0.13 | -0.34 | 0.23 | 0.32 | 0.23 | 0.24 | -0.09 | 0.61 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.84 | 0.88 | -5.23% | 7.48% | 59.3% |
| 2 | -0.66 | 0.90 | -1.88% | 4.19% | 33.2% |
| 5 | -0.22 | 0.91 | -0.63% | 3.00% | 23.8% |
| 10 | 0.01 | 0.85 | 0.04% | 2.26% | 17.9% |
| 20 | 0.03 | 0.64 | 0.10% | 1.68% | 13.3% |
| 40 | -0.06 | 0.38 | -0.21% | 1.26% | 10.0% |
| 60 | -0.14 | 0.23 | -0.51% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.04 | 0.03 | -0.02 | -0.06 | -0.07 | -0.03 | 0.00 | 0.04 | 0.05 | 0.05 | 0.03 | -0.00 | -0.04 | -0.02 | 0.04 | -0.07 | -0.15 | -0.13 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 2.05 | -0.00 | 2.92 | -3.12 | 2.66 | 1.76 |
| 2013 | 0.32 | 0.71 | -1.70 | 2.69 | -4.18 | -0.08 | -1.17 |
| 2014 | -0.34 | -0.30 | -1.80 | -0.70 | -4.85 | -0.72 | -1.46 |
| 2015 | -0.20 | -0.35 | -1.83 | 0.28 | -3.88 | -1.08 | -1.74 |
| 2016 | -0.50 | 1.29 | -0.32 | -0.89 | -5.04 | 2.06 | 1.21 |
| 2017 | 0.15 | 1.40 | -0.62 | 0.89 | -4.57 | 0.74 | -0.18 |
| 2018 | 0.11 | 0.36 | -1.54 | 1.22 | -3.44 | -0.60 | -1.43 |
| 2019 | -0.51 | 1.43 | -0.20 | -0.75 | -5.04 | 1.84 | 1.07 |
| 2020 | 0.54 | 1.58 | 1.08 | 2.11 | 0.97 | 1.00 | 0.70 |
| 2021 | 0.11 | 1.35 | 0.36 | 1.26 | -1.20 | 0.95 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.91

- Top 1% of name-days: 82% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.71% against 2.62%).
- Against the market: long side 1.47% a year (Sharpe 0.98), short side 1.15% (Sharpe 0.77; positive = its names lagged the market); long share 56%. Raw: long 9.35%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.33% | 0.28 | 0.33 |
| mid | 48% | 1.26% | 1.09 | 0.34 |
| high | 39% | 1.03% | 0.85 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.035% | -1.3% | 2013 |
| MGNX@2013-10-10 | MGNX | 0.032% | 1.2% | 1511 |
| UAUA@2006-02-02 | UAL | 0.028% | 1.1% | 2517 |
| TGI@2004-01-02 | TGI | 0.028% | 1.1% | 2517 |
| INSP@2004-01-02 | BCOR | -0.028% | -1.1% | 2517 |
| INSM@2004-01-02 | INSM | 0.026% | 1.0% | 2034 |
| VECO@2004-01-02 | VECO | 0.025% | 1.0% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.025% | -1.0% | 690 |
| DSW@2005-06-29 | DBI | 0.025% | 0.9% | 2075 |
| SDRL@2010-04-15 | SDRL | -0.025% | -0.9% | 1150 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00142 | 281.1% | -0.4003% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00109 | 193.5% | -0.2103% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00111 | 171.6% | 0.1911% | 0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00148 | 112.4% | -0.1664% | -0.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00086 | 172.2% | 0.1483% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00106 | 130.4% | 0.1378% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00080 | 168.1% | -0.1352% | -0.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00180 | 74.6% | 0.1341% | 0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00174 | -75.9% | 0.1317% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00117 | 109.7% | 0.1282% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.88

- Top 1% of name-days: 70% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 2.49% against 2.50%).
- Against the market: long side 1.33% a year (Sharpe 0.91), short side 1.17% (Sharpe 0.80; positive = its names lagged the market); long share 53%. Raw: long 9.21%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.48% | 0.42 | 0.33 |
| mid | 44% | 1.09% | 0.94 | 0.33 |
| high | 37% | 0.93% | 0.83 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.034% | 1.4% | 1501 |
| GME@2004-01-02 | GME | -0.030% | -1.2% | 2279 |
| CWEI@2004-01-02 |  | -0.030% | -1.2% | 1338 |
| HOLI@2008-08-01 | HOLI | 0.027% | 1.1% | 2390 |
| MXWL@2004-01-02 | MXWL | -0.027% | -1.1% | 901 |
| UAUA@2006-02-02 | UAL | 0.025% | 1.0% | 2517 |
| SSRI@2004-01-02 | SSRM | -0.025% | -1.0% | 2366 |
| CHRS@2014-11-06 | CHRS | 0.024% | 1.0% | 1488 |
| GTHX@2017-05-17 | GTHX | -0.023% | -0.9% | 858 |
| ASF@2004-01-02 | NSP | -0.022% | -0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00075 | 281.1% | -0.2120% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00075 | 230.9% | 0.1740% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00115 | 109.7% | 0.1264% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00080 | 145.0% | 0.1164% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00095 | 119.6% | 0.1132% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 130.4% | 0.1114% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00063 | 171.6% | 0.1075% | 0.4% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00120 | 82.0% | 0.0982% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00080 | 121.7% | 0.0968% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00091 | 99.8% | 0.0911% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.01 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **46,622**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
