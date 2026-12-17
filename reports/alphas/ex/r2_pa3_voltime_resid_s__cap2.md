# r2_pa3_voltime_resid_s__cap2

PA3 with the trading-time weight capped at 2.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.40** |
| Sharpe, gross, unsmoothed | 1.20 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.21 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.47 / 1.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.14 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 11.1% |
| cost-model cost a year | 3.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / 1.12% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.40 | 1.16 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 1.20 | 0.95 |
| residual Sharpe after momentum and reversal | 1.21 | 1.07 |
| Sharpe, gross, returns clipped at ±30% | 1.47 | 1.21 |
| rank IC x 100 | 0.10 | 0.10 |
| IC t-stat | 1.23 | 1.20 |
| P&L t-stat, gross, unsmoothed | 3.14 | 2.89 |
| Sharpe, gross, best-net half-life | 1.33 | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.35 |
| best-net half-life | 5 | 10 |
| style R² | 0.27 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.40 | **1.21** | -0.02 | 0.22 | 0.29 |
| unsmoothed (h0) | 1.20 | 0.94 | -0.00 | 0.24 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.27 | -0.01 | -0.09 | 0.04 | 0.15 | -0.08 | -0.45 | 0.02 | -0.16 | 0.04 | 0.13 | 0.11 | 0.04 | 0.00 | 0.27 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.57 | 1.20 | -2.62% | 4.36% | 34.6% |
| 2 | -0.02 | 1.40 | -0.04% | 1.98% | 15.7% |
| 5 | 0.25 | 1.33 | 0.39% | 1.40% | 11.1% |
| 10 | 0.25 | 1.13 | 0.40% | 1.15% | 9.1% |
| 20 | 0.18 | 0.91 | 0.31% | 0.98% | 7.8% |
| 40 | 0.12 | 0.72 | 0.21% | 0.86% | 6.8% |
| 60 | 0.08 | 0.62 | 0.16% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.14 | 0.19 | 0.19 | 0.18 | 0.15 | 0.14 | 0.14 | 0.13 | 0.14 | 0.14 | 0.06 | 0.06 | 0.02 | 0.04 | 0.05 | 0.03 | -0.03 | -0.03 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 0.73 | -1.22 | 0.67 | -3.44 | 1.25 | -0.16 |
| 2013 | 0.21 | 1.46 | -0.90 | 1.62 | -3.21 | 1.02 | -0.71 |
| 2014 | 0.31 | 1.16 | -0.68 | 1.05 | -2.66 | 0.65 | -0.69 |
| 2015 | 0.21 | 1.97 | 0.05 | 1.86 | -1.98 | 1.49 | 0.08 |
| 2016 | -0.19 | 0.59 | -1.03 | 0.10 | -3.23 | 1.13 | -0.09 |
| 2017 | 0.41 | 2.67 | 0.35 | 2.47 | -2.46 | 2.92 | 1.26 |
| 2018 | 0.30 | 2.03 | 0.28 | 2.71 | -0.89 | 1.47 | 0.16 |
| 2019 | -0.34 | 0.45 | -1.46 | -0.32 | -4.24 | 0.79 | -0.60 |
| 2020 | 0.15 | 1.38 | 0.66 | 1.23 | -0.08 | 1.16 | 0.62 |
| 2021 | 0.00 | 2.84 | 1.59 | 2.17 | -0.24 | 2.73 | 1.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.40

- Top 1% of name-days: 49% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.47 (return a year 2.21% against 2.19%).
- Against the market: long side 1.01% a year (Sharpe 1.21), short side 1.19% (Sharpe 1.40; positive = its names lagged the market); long share 46%. Raw: long 8.86%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.63% | 0.75 | 0.34 |
| mid | 44% | 0.97% | 1.21 | 0.33 |
| high | 27% | 0.60% | 0.73 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.034% | 1.6% | 1319 |
| WRLD@2004-01-02 | WRLD | 0.030% | 1.4% | 2475 |
| INSM@2004-01-02 | INSM | 0.029% | 1.3% | 2054 |
| TGI@2004-01-02 | TGI | 0.028% | 1.3% | 2503 |
| PRTA@2012-12-21 | PRTA | -0.025% | -1.2% | 1927 |
| WATT@2014-03-28 | WATT | 0.024% | 1.1% | 669 |
| SMTC@2004-01-02 | SMTC | 0.024% | 1.1% | 2490 |
| OMER@2009-10-08 | OMER | -0.024% | -1.1% | 1742 |
| RVNC@2014-02-06 | RVNC | 0.023% | 1.1% | 1500 |
| SNCR@2006-06-15 | SNCR | -0.023% | -1.0% | 1606 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00098 | 281.1% | -0.2752% | -1.3% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00073 | 229.0% | -0.1673% | -0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00103 | 151.2% | -0.1558% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00082 | 171.6% | 0.1399% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00111 | 119.6% | 0.1324% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00074 | 168.1% | 0.1252% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00095 | 130.4% | 0.1243% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00084 | 146.0% | 0.1225% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00104 | 108.0% | -0.1119% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00057 | 193.5% | -0.1105% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.20

- Top 1% of name-days: 59% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 2.06% against 2.00%).
- Against the market: long side 0.96% a year (Sharpe 1.09), short side 1.04% (Sharpe 1.15; positive = its names lagged the market); long share 48%. Raw: long 8.82%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.63% | 0.73 | 0.34 |
| mid | 39% | 0.78% | 0.96 | 0.33 |
| high | 30% | 0.60% | 0.70 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.039% | 2.0% | 1306 |
| SNCR@2006-06-15 | SNCR | -0.029% | -1.4% | 1601 |
| SPWRA@2008-09-30 | SPWR | 0.028% | 1.4% | 2308 |
| TGI@2004-01-02 | TGI | 0.025% | 1.3% | 2463 |
| APPY@2007-08-28 | RIOT | 0.025% | 1.3% | 439 |
| INSM@2004-01-02 | INSM | 0.025% | 1.2% | 2042 |
| WATT@2014-03-28 | WATT | 0.025% | 1.2% | 668 |
| TEX@2004-01-02 | TEX | 0.024% | 1.2% | 2472 |
| SMTC@2004-01-02 | SMTC | 0.024% | 1.2% | 2458 |
| CSTE@2012-03-22 | CSTE | 0.024% | 1.2% | 1666 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00093 | 281.1% | -0.2606% | -1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00056 | 295.4% | 0.1650% | 0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00090 | 168.1% | 0.1508% | 0.8% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00063 | 229.0% | -0.1448% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00098 | 145.0% | 0.1417% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00083 | 151.2% | -0.1250% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1228% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 130.4% | 0.1224% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00066 | 171.6% | 0.1134% | 0.6% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00148 | 76.6% | 0.1130% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.07 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **2,732**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
