# r2_pa3_voltime_resid_s__cap5

PA3 with the trading-time weight capped at 5.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.38** |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.19 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.46 / 1.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.07 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 11.1% |
| cost-model cost a year | 3.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 1.11% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.38 | 1.16 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.17 | 0.96 |
| residual Sharpe after momentum and reversal | 1.19 | 1.05 |
| Sharpe, gross, returns clipped at ±30% | 1.46 | 1.22 |
| rank IC x 100 | 0.09 | 0.11 |
| IC t-stat | 1.20 | 1.29 |
| P&L t-stat, gross, unsmoothed | 3.07 | 2.93 |
| Sharpe, gross, best-net half-life | 1.29 | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.35 |
| best-net half-life | 5 | 10 |
| style R² | 0.27 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.38 | **1.19** | -0.02 | 0.22 | 0.28 |
| unsmoothed (h0) | 1.17 | 0.91 | -0.00 | 0.24 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.27 | -0.01 | -0.09 | 0.04 | 0.14 | -0.09 | -0.44 | 0.02 | -0.16 | 0.04 | 0.13 | 0.12 | 0.04 | -0.01 | 0.27 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.61 | 1.17 | -2.66% | 4.35% | 34.5% |
| 2 | -0.05 | 1.38 | -0.08% | 1.97% | 15.6% |
| 5 | 0.22 | 1.29 | 0.33% | 1.40% | 11.1% |
| 10 | 0.20 | 1.09 | 0.32% | 1.14% | 9.1% |
| 20 | 0.14 | 0.87 | 0.24% | 0.98% | 7.8% |
| 40 | 0.08 | 0.69 | 0.15% | 0.85% | 6.8% |
| 60 | 0.06 | 0.60 | 0.11% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.14 | 0.19 | 0.19 | 0.18 | 0.15 | 0.13 | 0.12 | 0.11 | 0.13 | 0.13 | 0.06 | 0.06 | 0.01 | 0.04 | 0.04 | 0.03 | -0.03 | -0.03 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 0.63 | -1.34 | 0.51 | -3.59 | 1.02 | -0.41 |
| 2013 | 0.22 | 1.39 | -0.96 | 1.59 | -3.23 | 1.00 | -0.74 |
| 2014 | 0.32 | 1.23 | -0.62 | 1.16 | -2.58 | 0.76 | -0.59 |
| 2015 | 0.19 | 1.79 | -0.08 | 1.76 | -2.01 | 1.32 | -0.05 |
| 2016 | -0.20 | 0.61 | -1.01 | 0.11 | -3.25 | 1.13 | -0.09 |
| 2017 | 0.39 | 2.48 | 0.19 | 2.22 | -2.64 | 2.69 | 1.03 |
| 2018 | 0.29 | 1.87 | 0.13 | 2.54 | -1.04 | 1.24 | -0.06 |
| 2019 | -0.31 | 0.59 | -1.31 | -0.15 | -4.08 | 0.95 | -0.43 |
| 2020 | 0.13 | 1.26 | 0.54 | 1.10 | -0.21 | 1.05 | 0.50 |
| 2021 | 0.04 | 3.14 | 1.86 | 2.39 | -0.06 | 3.04 | 2.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.38

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.46 (return a year 2.18% against 2.14%).
- Against the market: long side 0.94% a year (Sharpe 1.15), short side 1.20% (Sharpe 1.41; positive = its names lagged the market); long share 44%. Raw: long 8.80%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.60% | 0.69 | 0.34 |
| mid | 46% | 0.98% | 1.21 | 0.33 |
| high | 26% | 0.56% | 0.70 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.032% | 1.5% | 1319 |
| WRLD@2004-01-02 | WRLD | 0.031% | 1.5% | 2475 |
| INSM@2004-01-02 | INSM | 0.027% | 1.3% | 2054 |
| WATT@2014-03-28 | WATT | 0.027% | 1.2% | 669 |
| PTCT@2013-06-20 | PTCT | 0.027% | 1.2% | 1825 |
| TGI@2004-01-02 | TGI | 0.027% | 1.2% | 2503 |
| PRTA@2012-12-21 | PRTA | -0.025% | -1.2% | 1920 |
| SNCR@2006-06-15 | SNCR | -0.024% | -1.1% | 1606 |
| GEB@2004-01-02 | INO | -0.024% | -1.1% | 1305 |
| OMER@2009-10-08 | OMER | -0.023% | -1.1% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00101 | 281.1% | -0.2832% | -1.3% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00074 | 229.0% | -0.1703% | -0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00100 | 151.2% | -0.1516% | -0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00083 | 168.1% | 0.1398% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00081 | 171.6% | 0.1388% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 130.4% | 0.1360% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00112 | 119.6% | 0.1336% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00086 | 146.0% | 0.1261% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00099 | 108.0% | -0.1066% | -0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00115 | 92.6% | -0.1061% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.17

- Top 1% of name-days: 58% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 2.03% against 1.95%).
- Against the market: long side 0.92% a year (Sharpe 1.05), short side 1.02% (Sharpe 1.13; positive = its names lagged the market); long share 47%. Raw: long 8.78%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.60% | 0.69 | 0.34 |
| mid | 41% | 0.79% | 0.97 | 0.33 |
| high | 28% | 0.55% | 0.66 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.037% | 1.9% | 1309 |
| SNCR@2006-06-15 | SNCR | -0.029% | -1.5% | 1597 |
| SPWRA@2008-09-30 | SPWR | 0.027% | 1.4% | 2306 |
| APPY@2007-08-28 | RIOT | 0.026% | 1.3% | 439 |
| TEX@2004-01-02 | TEX | 0.024% | 1.3% | 2469 |
| WATT@2014-03-28 | WATT | 0.024% | 1.3% | 666 |
| CSTE@2012-03-22 | CSTE | 0.024% | 1.2% | 1664 |
| TGI@2004-01-02 | TGI | 0.023% | 1.2% | 2462 |
| GEB@2004-01-02 | INO | -0.023% | -1.2% | 1305 |
| WRLD@2004-01-02 | WRLD | 0.023% | 1.2% | 2469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00096 | 281.1% | -0.2699% | -1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00059 | 295.4% | 0.1747% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00090 | 168.1% | 0.1509% | 0.8% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00063 | 229.0% | -0.1441% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 130.4% | 0.1303% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1214% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00080 | 151.2% | -0.1209% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00082 | 145.0% | 0.1188% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00067 | 171.6% | 0.1143% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00077 | 146.0% | 0.1127% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.07 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **2,746**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
