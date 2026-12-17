# r2_pa3_voltime_resid_s__tri

Minus the linearly weighted (newest 1, oldest 1/60) in-window PCA residual sum of trading-time returns over sd, no OU fit.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.46** |
| Sharpe, gross, unsmoothed | 1.31 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.29 / 1.09 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.55 / 1.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 12% / 10% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.45 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.45 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 10.8% |
| cost-model cost a year | 3.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 1.16% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.46 | 1.16 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.31 | 1.00 |
| residual Sharpe after momentum and reversal | 1.29 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 1.55 | 1.22 |
| rank IC x 100 | 0.11 | 0.09 |
| IC t-stat | 1.45 | 1.07 |
| P&L t-stat, gross, unsmoothed | 3.45 | 2.96 |
| Sharpe, gross, best-net half-life | 1.35 | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.32 |
| best-net half-life | 5 | 10 |
| style R² | 0.25 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.46 | **1.29** | -0.02 | 0.21 | 0.26 |
| unsmoothed (h0) | 1.31 | 1.09 | -0.00 | 0.22 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.27 | -0.01 | -0.09 | 0.05 | 0.13 | -0.09 | -0.43 | 0.02 | -0.16 | 0.04 | 0.13 | 0.12 | 0.04 | -0.01 | 0.25 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.31 | 1.31 | -2.17% | 4.11% | 32.6% |
| 2 | 0.10 | 1.46 | 0.15% | 1.88% | 14.9% |
| 5 | 0.31 | 1.35 | 0.49% | 1.36% | 10.8% |
| 10 | 0.30 | 1.16 | 0.48% | 1.12% | 8.9% |
| 20 | 0.23 | 0.95 | 0.39% | 0.97% | 7.7% |
| 40 | 0.15 | 0.75 | 0.28% | 0.86% | 6.8% |
| 60 | 0.10 | 0.62 | 0.20% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.16 | 0.20 | 0.20 | 0.17 | 0.14 | 0.14 | 0.13 | 0.13 | 0.14 | 0.13 | 0.07 | 0.07 | 0.02 | 0.06 | 0.05 | 0.03 | -0.02 | -0.03 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 0.66 | -1.17 | 0.26 | -3.57 | 1.17 | -0.19 |
| 2013 | 0.25 | 1.15 | -1.11 | 1.39 | -3.25 | 0.74 | -0.95 |
| 2014 | 0.43 | 1.48 | -0.30 | 1.52 | -2.08 | 0.89 | -0.41 |
| 2015 | 0.16 | 2.02 | 0.24 | 1.94 | -1.68 | 1.45 | 0.15 |
| 2016 | -0.18 | 0.79 | -0.75 | 0.39 | -2.75 | 1.24 | 0.07 |
| 2017 | 0.41 | 2.55 | 0.40 | 2.40 | -2.15 | 2.73 | 1.17 |
| 2018 | 0.32 | 1.94 | 0.29 | 2.70 | -0.66 | 1.39 | 0.13 |
| 2019 | -0.30 | 0.46 | -1.35 | -0.20 | -3.92 | 0.75 | -0.57 |
| 2020 | 0.11 | 1.35 | 0.66 | 1.25 | 0.04 | 1.15 | 0.61 |
| 2021 | 0.15 | 3.30 | 2.08 | 2.87 | 0.56 | 3.13 | 2.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.46

- Top 1% of name-days: 58% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.55 (return a year 2.32% against 2.28%).
- Against the market: long side 1.03% a year (Sharpe 1.22), short side 1.25% (Sharpe 1.50; positive = its names lagged the market); long share 45%. Raw: long 8.88%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.65% | 0.76 | 0.34 |
| mid | 44% | 1.01% | 1.26 | 0.33 |
| high | 27% | 0.61% | 0.76 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.032% | 1.4% | 669 |
| WRLD@2004-01-02 | WRLD | 0.031% | 1.3% | 2475 |
| INSM@2004-01-02 | INSM | 0.030% | 1.3% | 2054 |
| PTCT@2013-06-20 | PTCT | 0.030% | 1.3% | 1825 |
| SNTA@2007-02-06 | MDGL | 0.029% | 1.3% | 1319 |
| TGI@2004-01-02 | TGI | 0.028% | 1.2% | 2517 |
| HP@2004-01-02 | HP | 0.027% | 1.2% | 2517 |
| PRTA@2012-12-21 | PRTA | -0.027% | -1.2% | 1932 |
| BZH@2004-01-02 | BZH | 0.025% | 1.1% | 2307 |
| RVNC@2014-02-06 | RVNC | 0.025% | 1.1% | 1510 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00107 | 281.1% | -0.3010% | -1.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00124 | 151.2% | -0.1870% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00100 | 168.1% | 0.1678% | 0.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00072 | 229.0% | -0.1645% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1440% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00106 | 130.4% | 0.1387% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00115 | 119.6% | 0.1374% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00080 | 146.0% | 0.1173% | 0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00121 | 92.6% | -0.1117% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00056 | 193.5% | -0.1084% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.31

- Top 1% of name-days: 61% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.40 (return a year 2.25% against 2.18%).
- Against the market: long side 1.06% a year (Sharpe 1.17), short side 1.13% (Sharpe 1.29; positive = its names lagged the market); long share 48%. Raw: long 8.91%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.66% | 0.76 | 0.34 |
| mid | 40% | 0.86% | 1.07 | 0.33 |
| high | 30% | 0.65% | 0.78 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.033% | 1.5% | 1319 |
| SNCR@2006-06-15 | SNCR | -0.029% | -1.3% | 1602 |
| WATT@2014-03-28 | WATT | 0.028% | 1.3% | 669 |
| TGI@2004-01-02 | TGI | 0.028% | 1.3% | 2517 |
| HP@2004-01-02 | HP | 0.027% | 1.2% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.025% | 1.1% | 2331 |
| BZH@2004-01-02 | BZH | 0.025% | 1.1% | 2307 |
| INSM@2004-01-02 | INSM | 0.024% | 1.1% | 2050 |
| ICPT@2004-01-02 | ICPT | -0.024% | -1.1% | 2009 |
| APPY@2007-08-28 | RIOT | 0.024% | 1.1% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00105 | 281.1% | -0.2940% | -1.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00111 | 151.2% | -0.1681% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00089 | 168.1% | 0.1502% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00107 | 130.4% | 0.1397% | 0.6% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00059 | 229.0% | -0.1346% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00077 | 171.6% | 0.1313% | 0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00063 | 199.7% | -0.1259% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1237% | 0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00039 | 295.4% | 0.1140% | 0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00074 | 146.0% | 0.1077% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.09 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **2,816**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
