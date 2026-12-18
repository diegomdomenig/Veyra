# r2_pa25_cluster_rel_rev__sum5_p3

(b) against the correlation-weighted mean of the top 3 residual-correlation peers.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.02** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.79 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.08 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.27 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.24 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 13.5% |
| cost-model cost a year | 4.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 0.75% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.85 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.98 | 0.85 |
| residual Sharpe after momentum and reversal | 0.79 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.88 |
| rank IC x 100 | 0.03 | 0.03 |
| IC t-stat | 0.27 | 0.25 |
| P&L t-stat, gross, unsmoothed | 2.24 | 1.97 |
| Sharpe, gross, best-net half-life | 0.78 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.09 |
| best-net half-life | 20 | 20 |
| style R² | 0.60 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.02 | **0.79** | -0.09 | 0.50 | 0.64 |
| unsmoothed (h0) | 0.98 | 0.73 | -0.00 | 0.60 | 0.89 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.36 | 0.00 | -0.13 | 0.07 | 0.24 | -0.45 | -0.48 | -0.13 | -0.34 | 0.22 | 0.32 | 0.21 | 0.24 | -0.09 | 0.60 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.27 | 0.98 | -5.38% | 7.45% | 59.1% |
| 2 | -0.87 | 0.99 | -2.08% | 4.20% | 33.4% |
| 5 | -0.34 | 1.02 | -0.82% | 3.02% | 24.0% |
| 10 | -0.04 | 0.98 | -0.09% | 2.28% | 18.1% |
| 20 | 0.04 | 0.78 | 0.12% | 1.70% | 13.5% |
| 40 | 0.00 | 0.53 | 0.01% | 1.28% | 10.2% |
| 60 | -0.06 | 0.38 | -0.18% | 1.10% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.04 | 0.03 | -0.01 | -0.04 | -0.06 | -0.02 | 0.02 | 0.03 | 0.07 | 0.09 | 0.06 | 0.04 | -0.00 | -0.02 | 0.02 | -0.08 | -0.12 | -0.11 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 2.59 | 0.30 | 3.55 | -3.10 | 3.11 | 2.08 |
| 2013 | 0.27 | 0.79 | -2.05 | 3.02 | -5.08 | -0.22 | -1.50 |
| 2014 | -0.18 | -0.29 | -2.06 | -0.74 | -5.55 | -0.46 | -1.34 |
| 2015 | -0.07 | -0.31 | -2.07 | 0.69 | -4.41 | -0.94 | -1.74 |
| 2016 | -0.35 | 1.60 | -0.33 | -0.70 | -5.72 | 2.56 | 1.54 |
| 2017 | 0.19 | 1.15 | -1.27 | 1.21 | -5.15 | 0.49 | -0.62 |
| 2018 | 0.10 | 0.69 | -1.68 | 1.74 | -3.97 | -0.55 | -1.57 |
| 2019 | -0.52 | 1.20 | -0.74 | -0.96 | -6.24 | 1.77 | 0.83 |
| 2020 | 0.44 | 1.86 | 1.26 | 2.10 | 0.74 | 1.39 | 1.02 |
| 2021 | -0.06 | 1.25 | 0.05 | 1.03 | -1.89 | 0.75 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.02

- Top 1% of name-days: 78% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 2.55% against 2.45%).
- Against the market: long side 1.36% a year (Sharpe 1.06), short side 1.09% (Sharpe 0.88; positive = its names lagged the market); long share 55%. Raw: long 9.24%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.44% | 0.42 | 0.33 |
| mid | 44% | 1.08% | 1.04 | 0.33 |
| high | 38% | 0.93% | 0.98 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.031% | 1.3% | 1511 |
| INSP@2004-01-02 | BCOR | -0.028% | -1.1% | 2517 |
| LL@2007-11-09 | LL | 0.027% | 1.1% | 2075 |
| ADS@2004-01-02 | ADS | -0.027% | -1.1% | 2517 |
| TK@2004-01-02 | TK | -0.026% | -1.1% | 1742 |
| BTE@2006-03-27 | BTE | -0.025% | -1.0% | 979 |
| DSW@2005-06-29 | DBI | 0.025% | 1.0% | 2075 |
| TGI@2004-01-02 | TGI | 0.025% | 1.0% | 2517 |
| HA@2004-01-02 | HA | -0.023% | -1.0% | 2349 |
| CSTM@2013-05-23 | CSTM | 0.023% | 0.9% | 1695 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00109 | 281.1% | -0.3077% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00121 | 193.5% | -0.2332% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00105 | 171.6% | 0.1796% | 0.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00094 | 172.2% | 0.1626% | 0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00140 | 112.4% | -0.1571% | -0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00183 | 74.6% | 0.1362% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 130.4% | 0.1282% | 0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00106 | 120.1% | -0.1268% | -0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00158 | -75.9% | 0.1196% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00052 | 230.9% | 0.1194% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.98

- Top 1% of name-days: 70% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 2.32% against 2.32%).
- Against the market: long side 1.17% a year (Sharpe 0.95), short side 1.15% (Sharpe 0.94; positive = its names lagged the market); long share 50%. Raw: long 9.05%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.68% | 0.65 | 0.33 |
| mid | 40% | 0.93% | 0.91 | 0.33 |
| high | 30% | 0.71% | 0.79 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.035% | 1.5% | 1501 |
| GME@2004-01-02 | GME | -0.033% | -1.4% | 2279 |
| CHRS@2014-11-06 | CHRS | 0.027% | 1.2% | 1488 |
| CSTM@2013-05-23 | CSTM | 0.026% | 1.1% | 1695 |
| CWEI@2004-01-02 |  | -0.025% | -1.1% | 1338 |
| MYGN@2004-01-02 | MYGN | 0.024% | 1.0% | 2517 |
| UAUA@2006-02-02 | UAL | 0.023% | 1.0% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.023% | 1.0% | 2390 |
| NKTR@2004-01-02 | NKTR | -0.023% | -1.0% | 2511 |
| GCO@2004-01-02 | GCO | 0.022% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00080 | 230.9% | 0.1859% | 0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00063 | 281.1% | -0.1779% | -0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00092 | 172.2% | 0.1590% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00113 | 109.7% | 0.1237% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00071 | 171.6% | 0.1218% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 130.4% | 0.1132% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00088 | 119.6% | 0.1049% | 0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00080 | 121.7% | 0.0974% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00097 | 95.1% | -0.0925% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00064 | 145.0% | 0.0924% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.03 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **46,552**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
