# r2_nw71_busy_day_distraction__ctrl_nonews

Control: z[k] B[k] on NONEWS names (no article of any kind on k), |z| >= 0.5, decayed over rows k+1 .. k+10.

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.20** |
| Sharpe, gross, unsmoothed | -0.87 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.34 / -0.41 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.22 / -0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 321% / 15% / -19% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.39 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.67 |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -1.34 |
| annual return, net of 5 bps | -2.21% |
| daily turnover | 10.3% |
| cost-model cost a year | 3.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.37% / -0.29% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.20 | -0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.87 | -0.68 |
| residual Sharpe after momentum and reversal | -0.34 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | -0.22 | -0.24 |
| rank IC x 100 | -0.04 | -0.18 |
| IC t-stat | -0.39 | -1.19 |
| P&L t-stat, gross, unsmoothed | -2.35 | -2.02 |
| Sharpe, gross, best-net half-life | -0.20 | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 | -0.59 |
| best-net half-life | 60 | 60 |
| style R² | 0.70 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.20 | **-0.34** | 0.54 | -0.32 | 0.69 |
| unsmoothed (h0) | -0.87 | -0.41 | -0.00 | -0.53 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.29 | 0.03 | 0.11 | -0.07 | -0.20 | 0.67 | 0.33 | 0.28 | 0.32 | -0.31 | -0.35 | -0.27 | -0.26 | 0.17 | 0.70 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.01 | -0.87 | -12.83% | 10.36% | 82.2% |
| 2 | -3.15 | -1.04 | -8.80% | 5.66% | 44.9% |
| 5 | -2.36 | -0.91 | -6.67% | 3.85% | 30.6% |
| 10 | -1.87 | -0.80 | -5.34% | 2.82% | 22.4% |
| 20 | -1.37 | -0.58 | -4.03% | 2.05% | 16.3% |
| 40 | -0.89 | -0.33 | -2.82% | 1.52% | 12.1% |
| 60 | -0.67 | -0.20 | -2.21% | 1.30% | 10.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.01 | -0.11 | 0.10 | 0.08 | 0.02 | 0.07 | 0.08 | 0.15 | -0.03 | -0.11 | -0.11 | -0.04 | 0.14 | 0.08 | -0.02 | -0.00 | -0.02 | 0.09 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.45 | -1.85 | -2.55 | -3.07 | -10.70 | -1.85 | -2.55 |
| 2013 | -0.01 | -0.12 | -0.94 | -0.84 | -9.43 | -0.12 | -0.94 |
| 2014 | 0.30 | 0.71 | 0.05 | 1.14 | -4.98 | 0.71 | 0.05 |
| 2015 | -0.42 | 0.89 | 0.44 | -1.36 | -6.77 | 0.89 | 0.44 |
| 2016 | 0.29 | -0.73 | -1.43 | -0.39 | -5.87 | -0.73 | -1.43 |
| 2017 | 0.12 | -0.17 | -0.78 | -1.13 | -8.25 | -0.17 | -0.78 |
| 2018 | -0.37 | 0.89 | 0.37 | -1.87 | -8.14 | 0.89 | 0.37 |
| 2019 | 0.56 | -0.95 | -1.47 | 1.05 | -4.51 | -0.95 | -1.47 |
| 2020 | -0.64 | -0.47 | -0.71 | -1.98 | -3.80 | -0.47 | -0.71 |
| 2021 | 0.19 | -0.41 | -0.87 | -0.45 | -3.67 | -0.41 | -0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.20

- Top 1% of name-days: 321% of the gross P&L (15% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -0.72% against -0.65%).
- Against the market: long side -0.37% a year (Sharpe -0.20), short side -0.29% (Sharpe -0.18; positive = its names lagged the market); long share 56%. Raw: long 7.49%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 126% | -0.82% | -0.69 | 0.33 |
| mid | -53% | 0.35% | 0.24 | 0.34 |
| high | 28% | -0.18% | -0.13 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.100% | -15.4% | 2014 |
| BODY@2010-10-15 | BODY | -0.054% | 8.3% | 399 |
| CLVS@2011-11-16 | CLVS | 0.046% | -7.1% | 1866 |
| ALLK@2018-07-19 | ALLK | -0.046% | 7.0% | 610 |
| BCEI@2011-12-15 |  | 0.044% | -6.8% | 1590 |
| CRBP@2015-04-16 | CRBP | -0.038% | 5.9% | 859 |
| STMP@2004-01-02 |  | 0.037% | -5.6% | 2475 |
| RVNC@2014-02-06 | RVNC | 0.034% | -5.2% | 1510 |
| TREE@2008-08-21 | TREE | 0.033% | -5.0% | 1742 |
| CLN@2004-01-02 | CLSN | -0.032% | 4.8% | 21 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00309 | 281.1% | 0.8672% | -13.3% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00904 | -48.6% | -0.4389% | 6.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00336 | 110.5% | -0.3717% | 5.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00162 | 193.5% | 0.3138% | -4.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00313 | -81.2% | -0.2544% | 3.9% | yes |
| 2012-11-05 | NTE@2004-01-02 | NTE | 0.00574 | 41.2% | 0.2365% | -3.6% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00345 | 61.6% | 0.2125% | -3.3% |  |
| 2017-09-28 | HIIQ@2013-02-08 | HIIQ | -0.00878 | -24.2% | 0.2124% | -3.3% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00269 | -75.9% | -0.2045% | 3.1% |  |
| 2012-01-09 | IDIX@2004-07-22 | IDIX | -0.00515 | 37.0% | -0.1905% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.87

- Top 1% of name-days: 45% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe -0.87 (return a year -2.18% against -2.22%).
- Against the market: long side -1.13% a year (Sharpe -0.82), short side -1.10% (Sharpe -0.82; positive = its names lagged the market); long share 51%. Raw: long 6.74%, short -8.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | -0.72% | -0.66 | 0.34 |
| mid | 34% | -0.76% | -0.64 | 0.34 |
| high | 33% | -0.74% | -0.74 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.046% | -2.1% | 1900 |
| GCO@2004-01-02 | GCO | -0.035% | 1.6% | 2417 |
| CLF@2004-01-02 | CLF | 0.033% | -1.5% | 2151 |
| ACHC@2011-11-01 | ACHC | -0.028% | 1.3% | 2249 |
| UNFI@2004-01-02 | UNFI | 0.027% | -1.2% | 2469 |
| CHRS@2014-11-06 | CHRS | -0.026% | 1.2% | 1454 |
| CYTK@2004-04-29 | CYTK | -0.026% | 1.2% | 1116 |
| BAS@2005-12-09 | BAS | -0.025% | 1.1% | 1379 |
| BMRN@2004-01-02 | BMRN | -0.025% | 1.1% | 2435 |
| WATT@2014-03-28 | WATT | -0.025% | 1.1% | 624 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00117 | 281.1% | 0.3302% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00133 | 193.5% | -0.2570% | 1.2% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.00214 | -73.9% | -0.1580% | 0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00137 | 112.2% | 0.1534% | -0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00120 | 119.6% | -0.1433% | 0.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00160 | -87.3% | 0.1398% | -0.6% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00047 | 295.4% | -0.1391% | 0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00122 | 112.4% | 0.1370% | -0.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00118 | 110.5% | -0.1303% | 0.6% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00180 | -72.0% | 0.1298% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.06 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **81,615**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
