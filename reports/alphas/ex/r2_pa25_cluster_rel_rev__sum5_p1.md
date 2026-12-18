# r2_pa25_cluster_rel_rev__sum5_p1

(b) against the single most correlated residual peer (a pair per stock).

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.74 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.07 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 12% / -7% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.23 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.28 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -1.31 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 13.5% |
| cost-model cost a year | 4.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 0.59% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.88 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.97 | 0.88 |
| residual Sharpe after momentum and reversal | 0.74 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.92 |
| rank IC x 100 | 0.02 | 0.03 |
| IC t-stat | 0.23 | 0.31 |
| P&L t-stat, gross, unsmoothed | 2.28 | 2.08 |
| Sharpe, gross, best-net half-life | 0.69 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.08 |
| best-net half-life | 20 | 20 |
| style R² | 0.56 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.99 | **0.74** | -0.08 | 0.40 | 0.60 |
| unsmoothed (h0) | 0.97 | 0.63 | -0.01 | 0.49 | 0.83 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.34 | -0.01 | -0.11 | 0.07 | 0.22 | -0.44 | -0.46 | -0.12 | -0.35 | 0.21 | 0.30 | 0.19 | 0.22 | -0.09 | 0.56 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.90 | 0.97 | -5.78% | 7.45% | 59.1% |
| 2 | -1.25 | 0.99 | -2.50% | 4.22% | 33.5% |
| 5 | -0.65 | 0.99 | -1.31% | 3.04% | 24.1% |
| 10 | -0.32 | 0.91 | -0.66% | 2.29% | 18.2% |
| 20 | -0.19 | 0.69 | -0.43% | 1.71% | 13.5% |
| 40 | -0.21 | 0.42 | -0.51% | 1.28% | 10.2% |
| 60 | -0.26 | 0.27 | -0.66% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.04 | 0.04 | -0.04 | -0.08 | -0.07 | -0.04 | 0.01 | 0.04 | 0.08 | 0.07 | 0.05 | 0.04 | -0.01 | -0.02 | 0.01 | -0.07 | -0.10 | -0.11 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 2.62 | 0.04 | 3.67 | -3.45 | 3.04 | 1.87 |
| 2013 | 0.25 | 0.74 | -2.36 | 3.39 | -5.43 | -0.46 | -1.90 |
| 2014 | -0.22 | -0.36 | -2.28 | -1.01 | -6.46 | -0.77 | -1.66 |
| 2015 | -0.08 | -0.24 | -2.32 | 0.21 | -5.48 | -0.66 | -1.64 |
| 2016 | -0.23 | 1.63 | -0.56 | -0.43 | -6.20 | 2.53 | 1.36 |
| 2017 | 0.20 | 0.34 | -2.30 | 1.22 | -5.88 | -0.34 | -1.63 |
| 2018 | 0.16 | 1.08 | -1.63 | 2.08 | -4.56 | -0.53 | -1.76 |
| 2019 | -0.50 | 0.53 | -1.68 | -1.15 | -7.02 | 1.34 | 0.22 |
| 2020 | 0.30 | 2.07 | 1.30 | 2.07 | 0.41 | 1.59 | 1.12 |
| 2021 | -0.12 | 1.12 | -0.31 | 0.85 | -2.68 | 0.61 | -0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.99

- Top 1% of name-days: 73% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.09% against 1.98%).
- Against the market: long side 1.05% a year (Sharpe 0.94), short side 0.93% (Sharpe 0.89; positive = its names lagged the market); long share 53%. Raw: long 8.93%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.32% | 0.34 | 0.33 |
| mid | 46% | 0.92% | 0.98 | 0.33 |
| high | 37% | 0.74% | 0.89 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.060% | -3.0% | 2013 |
| WLT@2004-01-02 | WLT | -0.028% | -1.4% | 667 |
| CRZO@2004-01-02 |  | 0.028% | 1.4% | 2013 |
| MGNX@2013-10-10 | MGNX | 0.026% | 1.3% | 1511 |
| BCRX@2004-01-02 | BCRX | -0.026% | -1.3% | 979 |
| BTE@2006-03-27 | BTE | -0.026% | -1.3% | 970 |
| SDRL@2010-04-15 | SDRL | -0.025% | -1.3% | 1150 |
| ADS@2004-01-02 | ADS | -0.023% | -1.2% | 2517 |
| ECOM@2013-05-23 | ECOM | 0.023% | 1.2% | 670 |
| CDE@2004-01-02 | CDE | -0.023% | -1.2% | 1949 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00198 | 281.1% | -0.5554% | -2.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00130 | 193.5% | -0.2509% | -1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00113 | 172.2% | 0.1947% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00109 | 171.6% | 0.1863% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00093 | 168.1% | -0.1566% | -0.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00166 | 74.6% | 0.1237% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 130.4% | 0.1227% | 0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00106 | 112.4% | -0.1197% | -0.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00134 | 87.0% | 0.1166% | 0.6% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00162 | 70.5% | -0.1140% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.97

- Top 1% of name-days: 64% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 1.95% against 1.92%).
- Against the market: long side 0.97% a year (Sharpe 0.89), short side 0.95% (Sharpe 0.95; positive = its names lagged the market); long share 50%. Raw: long 8.85%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.58% | 0.62 | 0.33 |
| mid | 34% | 0.65% | 0.71 | 0.33 |
| high | 36% | 0.70% | 0.90 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.040% | -2.1% | 2004 |
| W@2014-10-02 | W | -0.028% | -1.5% | 1572 |
| MGNX@2013-10-10 | MGNX | 0.028% | 1.4% | 1501 |
| WLT@2004-01-02 | WLT | -0.025% | -1.3% | 667 |
| FPRX@2013-09-18 | FPRX | -0.025% | -1.3% | 1151 |
| CHRS@2014-11-06 | CHRS | 0.025% | 1.3% | 1488 |
| CWEI@2004-01-02 |  | -0.024% | -1.2% | 1337 |
| NKTR@2004-01-02 | NKTR | -0.023% | -1.2% | 2493 |
| AA@2016-11-01 | AA | -0.023% | -1.2% | 1047 |
| BLI@2004-01-02 | BIG | 0.022% | 1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00089 | 281.1% | -0.2507% | -1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00100 | 172.2% | 0.1720% | 0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00066 | 171.6% | 0.1124% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00086 | 130.4% | 0.1117% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00097 | 109.7% | 0.1060% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00103 | 95.1% | -0.0980% | -0.5% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00114 | 78.7% | -0.0901% | -0.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00101 | -87.3% | -0.0883% | -0.5% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00085 | 97.6% | 0.0834% | 0.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00085 | 95.9% | 0.0819% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.10 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **46,496**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
