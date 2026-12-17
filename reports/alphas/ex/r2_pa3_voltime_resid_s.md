# r2_pa3_voltime_resid_s

Minus the 60-session OU s-score of the PCA residual (15 frozen eigenportfolios, rebuilt every 21 sessions) of returns in trading time, x min(Vbar10 / dv, 3); bars to t-1.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.38** |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.19 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.46 / 1.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.08 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.98 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 11.1% |
| cost-model cost a year | 3.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 1.10% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.38 | 1.15 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 1.17 | 0.94 |
| residual Sharpe after momentum and reversal | 1.19 | 1.07 |
| Sharpe, gross, returns clipped at ±30% | 1.46 | 1.20 |
| rank IC x 100 | 0.09 | 0.11 |
| IC t-stat | 1.20 | 1.23 |
| P&L t-stat, gross, unsmoothed | 3.08 | 2.88 |
| Sharpe, gross, best-net half-life | 1.30 | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.34 |
| best-net half-life | 5 | 10 |
| style R² | 0.27 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.38 | **1.19** | -0.02 | 0.22 | 0.28 |
| unsmoothed (h0) | 1.17 | 0.91 | -0.00 | 0.24 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.27 | -0.01 | -0.09 | 0.05 | 0.14 | -0.08 | -0.45 | 0.02 | -0.16 | 0.04 | 0.13 | 0.12 | 0.04 | -0.00 | 0.27 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.61 | 1.17 | -2.66% | 4.36% | 34.6% |
| 2 | -0.04 | 1.38 | -0.07% | 1.97% | 15.7% |
| 5 | 0.22 | 1.30 | 0.34% | 1.40% | 11.1% |
| 10 | 0.21 | 1.09 | 0.34% | 1.15% | 9.1% |
| 20 | 0.15 | 0.88 | 0.24% | 0.98% | 7.8% |
| 40 | 0.09 | 0.70 | 0.16% | 0.85% | 6.8% |
| 60 | 0.06 | 0.60 | 0.12% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.14 | 0.19 | 0.19 | 0.18 | 0.15 | 0.13 | 0.13 | 0.12 | 0.13 | 0.13 | 0.06 | 0.06 | 0.02 | 0.04 | 0.04 | 0.03 | -0.03 | -0.03 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 0.63 | -1.33 | 0.51 | -3.60 | 1.05 | -0.37 |
| 2013 | 0.20 | 1.32 | -1.04 | 1.47 | -3.36 | 0.90 | -0.84 |
| 2014 | 0.32 | 1.23 | -0.63 | 1.14 | -2.59 | 0.73 | -0.61 |
| 2015 | 0.20 | 1.89 | 0.00 | 1.82 | -1.99 | 1.42 | 0.03 |
| 2016 | -0.19 | 0.64 | -0.99 | 0.16 | -3.19 | 1.15 | -0.07 |
| 2017 | 0.39 | 2.43 | 0.13 | 2.22 | -2.64 | 2.67 | 1.01 |
| 2018 | 0.29 | 1.91 | 0.18 | 2.58 | -1.00 | 1.33 | 0.03 |
| 2019 | -0.31 | 0.54 | -1.37 | -0.21 | -4.13 | 0.88 | -0.50 |
| 2020 | 0.14 | 1.31 | 0.59 | 1.14 | -0.17 | 1.10 | 0.55 |
| 2021 | 0.02 | 3.06 | 1.79 | 2.31 | -0.12 | 2.97 | 1.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.38

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.46 (return a year 2.19% against 2.15%).
- Against the market: long side 0.96% a year (Sharpe 1.16), short side 1.19% (Sharpe 1.40; positive = its names lagged the market); long share 45%. Raw: long 8.82%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.61% | 0.72 | 0.34 |
| mid | 45% | 0.97% | 1.20 | 0.33 |
| high | 27% | 0.58% | 0.71 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.032% | 1.5% | 1319 |
| WRLD@2004-01-02 | WRLD | 0.031% | 1.4% | 2475 |
| TGI@2004-01-02 | TGI | 0.027% | 1.3% | 2503 |
| INSM@2004-01-02 | INSM | 0.027% | 1.2% | 2054 |
| WATT@2014-03-28 | WATT | 0.026% | 1.2% | 669 |
| PRTA@2012-12-21 | PRTA | -0.025% | -1.2% | 1923 |
| PTCT@2013-06-20 | PTCT | 0.025% | 1.2% | 1825 |
| SNCR@2006-06-15 | SNCR | -0.025% | -1.1% | 1606 |
| OMER@2009-10-08 | OMER | -0.023% | -1.1% | 1742 |
| TEX@2004-01-02 | TEX | 0.023% | 1.1% | 2500 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00099 | 281.1% | -0.2783% | -1.3% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00074 | 229.0% | -0.1695% | -0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00100 | 151.2% | -0.1516% | -0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00084 | 168.1% | 0.1417% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00081 | 171.6% | 0.1387% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00112 | 119.6% | 0.1342% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00101 | 130.4% | 0.1319% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00086 | 146.0% | 0.1261% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00099 | 108.0% | -0.1066% | -0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00115 | 92.6% | -0.1066% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.17

- Top 1% of name-days: 57% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 2.02% against 1.95%).
- Against the market: long side 0.93% a year (Sharpe 1.07), short side 1.01% (Sharpe 1.12; positive = its names lagged the market); long share 48%. Raw: long 8.79%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.62% | 0.71 | 0.34 |
| mid | 39% | 0.76% | 0.95 | 0.33 |
| high | 29% | 0.56% | 0.67 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.037% | 1.9% | 1308 |
| SNCR@2006-06-15 | SNCR | -0.030% | -1.6% | 1598 |
| SPWRA@2008-09-30 | SPWR | 0.027% | 1.4% | 2306 |
| APPY@2007-08-28 | RIOT | 0.026% | 1.3% | 439 |
| WATT@2014-03-28 | WATT | 0.025% | 1.3% | 667 |
| TEX@2004-01-02 | TEX | 0.024% | 1.2% | 2469 |
| CSTE@2012-03-22 | CSTE | 0.024% | 1.2% | 1664 |
| TGI@2004-01-02 | TGI | 0.024% | 1.2% | 2463 |
| GEB@2004-01-02 | INO | -0.023% | -1.2% | 1305 |
| TRUP@2014-07-18 | TRUP | -0.023% | -1.2% | 935 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00094 | 281.1% | -0.2634% | -1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00059 | 295.4% | 0.1730% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00093 | 168.1% | 0.1565% | 0.8% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00063 | 229.0% | -0.1435% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 130.4% | 0.1273% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1227% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00083 | 145.0% | 0.1199% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00079 | 151.2% | -0.1196% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00066 | 171.6% | 0.1134% | 0.6% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00146 | 76.6% | 0.1119% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.07 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **2,704**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
