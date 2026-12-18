# r2_pa3_voltime_resid_s__p75

PA3 with the weight (Vbar / dv)^0.75, clipped to [1/3, 3] (exponent plateau).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.38** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.16 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.44 / 1.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.93 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 9.1% |
| cost-model cost a year | 2.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 1.10% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.38 | 1.26 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.22 | 1.14 |
| residual Sharpe after momentum and reversal | 1.16 | 1.12 |
| Sharpe, gross, returns clipped at ±30% | 1.44 | 1.30 |
| rank IC x 100 | 0.10 | 0.12 |
| IC t-stat | 1.20 | 1.39 |
| P&L t-stat, gross, unsmoothed | 2.93 | 3.01 |
| Sharpe, gross, best-net half-life | 1.13 | 1.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.39 |
| best-net half-life | 10 | 10 |
| style R² | 0.28 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.38 | **1.16** | -0.01 | 0.25 | 0.32 |
| unsmoothed (h0) | 1.22 | 0.94 | -0.00 | 0.30 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.30 | -0.01 | -0.10 | 0.06 | 0.17 | -0.10 | -0.42 | 0.02 | -0.20 | 0.09 | 0.15 | 0.14 | 0.12 | -0.02 | 0.28 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.38 | 1.22 | -2.44% | 4.35% | 34.5% |
| 2 | 0.01 | 1.38 | 0.02% | 1.98% | 15.7% |
| 5 | 0.26 | 1.31 | 0.42% | 1.40% | 11.1% |
| 10 | 0.27 | 1.13 | 0.43% | 1.15% | 9.1% |
| 20 | 0.20 | 0.92 | 0.34% | 0.98% | 7.8% |
| 40 | 0.16 | 0.75 | 0.29% | 0.86% | 6.8% |
| 60 | 0.15 | 0.68 | 0.29% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.14 | 0.17 | 0.17 | 0.16 | 0.14 | 0.11 | 0.11 | 0.09 | 0.13 | 0.13 | 0.08 | 0.07 | 0.02 | 0.03 | 0.03 | 0.03 | -0.03 | -0.03 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 1.08 | -0.92 | 1.03 | -3.13 | 1.70 | 0.55 |
| 2013 | 0.26 | 1.53 | -0.90 | 1.69 | -3.16 | 0.61 | -0.91 |
| 2014 | 0.22 | 0.76 | -1.06 | 0.70 | -2.92 | -0.24 | -1.32 |
| 2015 | 0.19 | 1.75 | -0.18 | 1.91 | -1.92 | 0.32 | -0.80 |
| 2016 | -0.14 | 0.75 | -0.95 | 0.38 | -3.13 | 1.51 | 0.45 |
| 2017 | 0.41 | 2.47 | 0.26 | 2.40 | -2.34 | 2.90 | 1.60 |
| 2018 | 0.30 | 1.90 | 0.19 | 2.73 | -0.78 | 0.47 | -0.60 |
| 2019 | -0.40 | 0.25 | -1.61 | -0.69 | -4.57 | 0.91 | -0.19 |
| 2020 | 0.13 | 1.55 | 0.90 | 1.48 | 0.32 | 1.24 | 0.81 |
| 2021 | 0.06 | 2.91 | 1.66 | 2.12 | -0.27 | 2.73 | 1.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.38

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.44 (return a year 2.25% against 2.25%).
- Against the market: long side 1.06% a year (Sharpe 1.23), short side 1.18% (Sharpe 1.36; positive = its names lagged the market); long share 47%. Raw: long 8.94%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.56% | 0.60 | 0.34 |
| mid | 42% | 0.94% | 1.17 | 0.33 |
| high | 33% | 0.74% | 0.95 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.033% | 1.5% | 2054 |
| TGI@2004-01-02 | TGI | 0.032% | 1.4% | 2507 |
| WRLD@2004-01-02 | WRLD | 0.028% | 1.3% | 2517 |
| SNTA@2007-02-06 | MDGL | 0.027% | 1.2% | 1318 |
| ICPT@2012-10-11 | ICPT | -0.027% | -1.2% | 2013 |
| WATT@2014-03-28 | WATT | 0.026% | 1.2% | 669 |
| SPWRA@2008-09-30 | SPWR | 0.024% | 1.1% | 2322 |
| PRTA@2012-12-21 | PRTA | -0.024% | -1.1% | 1908 |
| SMTC@2004-01-02 | SMTC | 0.024% | 1.1% | 2481 |
| SEDG@2015-03-26 | SEDG | 0.024% | 1.1% | 1436 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00101 | 281.1% | -0.2852% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00083 | 168.1% | 0.1390% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 130.4% | 0.1339% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00078 | 171.6% | 0.1330% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00108 | 119.6% | 0.1292% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00079 | 151.2% | -0.1193% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00082 | 140.1% | 0.1155% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00055 | 199.7% | -0.1099% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00088 | 124.5% | 0.1094% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00096 | 112.2% | -0.1077% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.22

- Top 1% of name-days: 55% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 2.19% against 2.16%).
- Against the market: long side 1.10% a year (Sharpe 1.18), short side 1.06% (Sharpe 1.13; positive = its names lagged the market); long share 51%. Raw: long 8.99%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.53% | 0.55 | 0.34 |
| mid | 39% | 0.84% | 1.02 | 0.33 |
| high | 37% | 0.80% | 0.96 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.033% | 1.5% | 1301 |
| SNCR@2006-06-15 | SNCR | -0.031% | -1.4% | 1599 |
| WATT@2014-03-28 | WATT | 0.030% | 1.4% | 666 |
| INSM@2004-01-02 | INSM | 0.029% | 1.3% | 2036 |
| TGI@2004-01-02 | TGI | 0.028% | 1.3% | 2458 |
| TEX@2004-01-02 | TEX | 0.027% | 1.2% | 2483 |
| SPWRA@2008-09-30 | SPWR | 0.026% | 1.2% | 2311 |
| ICPT@2012-10-11 | ICPT | -0.026% | -1.2% | 1997 |
| CLVS@2011-11-16 | CLVS | 0.024% | 1.1% | 1900 |
| HRTX@2014-01-23 | HRTX | 0.024% | 1.1% | 1614 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00097 | 281.1% | -0.2713% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00094 | 168.1% | 0.1581% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1366% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 130.4% | 0.1306% | 0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00064 | 199.7% | -0.1282% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1235% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00064 | 170.8% | 0.1099% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00086 | 124.5% | 0.1077% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00061 | 171.6% | 0.1048% | 0.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00109 | 96.0% | -0.1045% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.07 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **10,474**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
