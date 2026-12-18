# r2_pr37_max_on_vs_id__cum_on_ctrl

Control: minus the 21-session overnight log return (no MAX).

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.64 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.38 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 140% / 13% / -5% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.05 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.00 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 7.4% |
| cost-model cost a year | 2.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 0.45% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.32 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.32 | 0.28 |
| residual Sharpe after momentum and reversal | 0.64 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.34 |
| rank IC x 100 | -0.00 | 0.09 |
| IC t-stat | -0.05 | 0.76 |
| P&L t-stat, gross, unsmoothed | 1.00 | 0.97 |
| Sharpe, gross, best-net half-life | 0.33 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.16 |
| best-net half-life | 10 | 5 |
| style R² | 0.47 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.39 | **0.64** | -0.28 | 0.08 | 0.38 |
| unsmoothed (h0) | 0.32 | 0.29 | -0.20 | 0.18 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.17 | -0.10 | 0.02 | 0.00 | 0.05 | -0.61 | -0.04 | -0.18 | -0.28 | 0.25 | 0.29 | 0.19 | 0.18 | -0.18 | 0.47 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.25 | 0.32 | -2.48% | 2.88% | 22.8% |
| 2 | -0.50 | 0.39 | -0.99% | 1.52% | 12.0% |
| 5 | -0.29 | 0.39 | -0.61% | 1.16% | 9.2% |
| 10 | -0.21 | 0.33 | -0.46% | 0.94% | 7.4% |
| 20 | -0.21 | 0.19 | -0.52% | 0.74% | 5.9% |
| 40 | -0.25 | 0.05 | -0.68% | 0.58% | 4.6% |
| 60 | -0.28 | -0.01 | -0.79% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.01 | -0.04 | -0.02 | -0.02 | -0.03 | -0.05 | -0.01 | -0.01 | -0.08 | -0.07 | -0.12 | -0.12 | -0.16 | -0.12 | -0.11 | -0.12 | -0.16 | -0.19 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 1.45 | 0.41 | 1.80 | -0.68 | 1.31 | 0.50 |
| 2013 | -0.22 | -1.11 | -2.17 | -1.48 | -3.83 | -1.04 | -1.88 |
| 2014 | -0.05 | 0.87 | -0.03 | 0.28 | -1.76 | 0.77 | 0.07 |
| 2015 | -0.37 | -0.68 | -1.29 | -0.50 | -1.99 | -0.86 | -1.34 |
| 2016 | 0.27 | 2.03 | 1.25 | 1.93 | -0.05 | 1.89 | 1.29 |
| 2017 | -0.19 | 0.32 | -0.56 | 0.06 | -2.05 | 0.21 | -0.47 |
| 2018 | 0.09 | 0.97 | 0.09 | 1.19 | -0.98 | 1.08 | 0.40 |
| 2019 | 0.14 | 1.17 | 0.38 | 0.60 | -1.34 | 1.43 | 0.80 |
| 2020 | 0.21 | 0.23 | -0.18 | 0.92 | 0.00 | -0.03 | -0.36 |
| 2021 | -0.32 | -0.40 | -0.98 | -1.08 | -2.48 | -0.37 | -0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.39

- Top 1% of name-days: 140% of the gross P&L (13% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.78% against 0.81%).
- Against the market: long side 0.31% a year (Sharpe 0.25), short side 0.49% (Sharpe 0.39; positive = its names lagged the market); long share 39%. Raw: long 8.18%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.04% | -0.04 | 0.35 |
| mid | 57% | 0.46% | 0.45 | 0.34 |
| high | 49% | 0.39% | 0.37 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.046% | 5.7% | 1951 |
| LL@2007-11-09 | LL | 0.045% | 5.6% | 2075 |
| ICPT@2012-10-11 | ICPT | 0.040% | 4.9% | 2014 |
| AMC@2013-12-18 | AMC | -0.038% | -4.8% | 1491 |
| GME@2004-01-02 | GME | -0.035% | -4.4% | 2285 |
| YELL@2004-01-02 | YRCW | 0.035% | 4.4% | 1386 |
| OSTK@2004-01-02 | OSTK | -0.034% | -4.3% | 2181 |
| ANGI@2011-11-17 | ANGI | -0.033% | -4.1% | 2034 |
| IRTC@2016-10-20 | IRTC | -0.033% | -4.1% | 1048 |
| CONN@2004-01-02 | CONN | -0.033% | -4.0% | 1970 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00126 | 295.4% | 0.3731% | 4.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00112 | 281.1% | 0.3153% | 3.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00164 | 140.1% | 0.2294% | 2.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00122 | 172.2% | -0.2105% | -2.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00105 | 193.5% | -0.2027% | -2.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00079 | 199.7% | -0.1578% | -2.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00099 | 151.2% | 0.1501% | 1.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00130 | 103.9% | 0.1346% | 1.7% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00139 | -91.8% | 0.1274% | 1.6% | yes |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00085 | 146.0% | -0.1239% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: 108% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.69% against 0.64%).
- Against the market: long side 0.36% a year (Sharpe 0.28), short side 0.28% (Sharpe 0.23; positive = its names lagged the market); long share 56%. Raw: long 8.24%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.10% | -0.10 | 0.34 |
| mid | 52% | 0.33% | 0.31 | 0.34 |
| high | 64% | 0.41% | 0.42 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.045% | 7.0% | 1951 |
| LL@2007-11-09 | LL | 0.044% | 6.9% | 2075 |
| GME@2004-01-02 | GME | -0.044% | -6.9% | 2285 |
| ICPT@2012-10-11 | ICPT | 0.040% | 6.2% | 2014 |
| ANGI@2011-11-17 | ANGI | -0.039% | -6.1% | 2034 |
| OSTK@2004-01-02 | OSTK | -0.039% | -6.0% | 2181 |
| CONN@2004-01-02 | CONN | -0.032% | -4.9% | 1970 |
| AMC@2013-12-18 | AMC | -0.031% | -4.8% | 1491 |
| YELL@2004-01-02 | YRCW | 0.030% | 4.7% | 1386 |
| TSLA@2010-06-29 | TSLA | -0.030% | -4.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00117 | 281.1% | 0.3278% | 5.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00096 | 295.4% | 0.2826% | 4.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00088 | 193.5% | -0.1696% | -2.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00098 | 172.2% | -0.1696% | -2.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00117 | 140.1% | 0.1645% | 2.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00115 | 130.0% | -0.1494% | -2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00114 | 130.4% | 0.1487% | 2.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00208 | 68.6% | -0.1426% | -2.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00070 | 199.7% | -0.1403% | -2.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00160 | 85.8% | -0.1376% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.10 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **18,804**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
