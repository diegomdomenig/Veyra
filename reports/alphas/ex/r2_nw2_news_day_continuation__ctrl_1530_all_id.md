# r2_nw2_news_day_continuation__ctrl_1530_all_id

Control for __1530_id: the same intraday-part score on every name with |z1530[t]| >= 0.5.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.23** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.20 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.24 / -0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 257% / 15% / -32% |
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.87 |
| IC t-stat (Newey-West, 10 lags) | -2.28 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0033 / -2.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -1.42 |
| annual return, net of 5 bps | -2.64% |
| daily turnover | 12.1% |
| cost-model cost a year | 4.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.30% / -0.56% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.23 | -0.05 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.37 | -0.05 |
| residual Sharpe after momentum and reversal | -0.20 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | -0.24 | -0.08 |
| rank IC x 100 | -0.32 | -0.34 |
| IC t-stat | -2.28 | -2.05 |
| P&L t-stat, gross, unsmoothed | -1.11 | -0.15 |
| Sharpe, gross, best-net half-life | -0.23 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 | -0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.71 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.23 | **-0.20** | 0.56 | -0.47 | 0.68 |
| unsmoothed (h0) | -0.37 | 0.03 | -0.05 | -0.42 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.28 | -0.33 | 0.01 | 0.10 | -0.08 | -0.19 | 0.61 | 0.46 | 0.22 | 0.30 | -0.28 | -0.36 | -0.25 | -0.27 | 0.15 | 0.71 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.16 | -0.37 | -13.59% | 12.12% | 96.2% |
| 2 | -2.61 | -0.75 | -9.62% | 6.61% | 52.5% |
| 5 | -2.12 | -0.84 | -7.90% | 4.52% | 35.9% |
| 10 | -1.81 | -0.83 | -6.58% | 3.31% | 26.3% |
| 20 | -1.41 | -0.66 | -5.05% | 2.42% | 19.2% |
| 40 | -0.95 | -0.39 | -3.48% | 1.79% | 14.2% |
| 60 | -0.70 | -0.23 | -2.64% | 1.53% | 12.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | 0.07 | -0.04 | -0.07 | 0.13 | 0.02 | -0.04 | 0.02 | 0.12 | 0.20 | 0.02 | -0.13 | -0.14 | -0.05 | 0.11 | 0.05 | -0.00 | -0.02 | -0.03 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | -2.00 | -2.62 | -0.67 | -8.18 | -2.00 | -2.62 |
| 2013 | -0.24 | 0.19 | -0.66 | -0.74 | -8.57 | 0.19 | -0.66 |
| 2014 | -0.13 | 0.76 | 0.13 | 0.25 | -5.30 | 0.76 | 0.13 |
| 2015 | -0.47 | 1.05 | 0.60 | -0.34 | -5.40 | 1.05 | 0.60 |
| 2016 | -0.64 | -0.96 | -1.68 | -1.40 | -6.02 | -0.96 | -1.68 |
| 2017 | -0.59 | 0.13 | -0.57 | -0.87 | -7.38 | 0.13 | -0.57 |
| 2018 | -0.54 | 1.21 | 0.61 | -2.24 | -8.71 | 1.21 | 0.61 |
| 2019 | -0.02 | -1.36 | -2.00 | 1.19 | -3.88 | -1.36 | -2.00 |
| 2020 | -0.37 | -0.70 | -0.94 | -0.37 | -2.10 | -0.70 | -0.94 |
| 2021 | -0.19 | -0.37 | -0.84 | -0.06 | -3.04 | -0.37 | -0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.23

- Top 1% of name-days: 257% of the gross P&L (15% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.88% against -0.86%).
- Against the market: long side -0.30% a year (Sharpe -0.15), short side -0.56% (Sharpe -0.28; positive = its names lagged the market); long share 35%. Raw: long 7.56%, short -8.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 101% | -0.86% | -0.63 | 0.33 |
| mid | -28% | 0.24% | 0.16 | 0.34 |
| high | 28% | -0.24% | -0.14 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INHX@2004-06-04 |  | -0.109% | 12.7% | 40 |
| IPOC@2020-06-12 | CLOV | 0.091% | -10.6% | 128 |
| STRP@2013-08-01 |  | 0.064% | -7.4% | 565 |
| ICPT@2012-10-11 | ICPT | 0.055% | -6.4% | 2011 |
| MVIS@2004-01-02 | MVIS | 0.050% | -5.8% | 232 |
| CCw@2015-06-19 | CC | 0.049% | -5.7% | 1385 |
| AVII@2004-01-02 | SRPT | -0.049% | 5.7% | 2326 |
| BODY@2010-10-15 | BODY | 0.046% | -5.4% | 399 |
| TERP@2014-07-18 |  | 0.041% | -4.8% | 1281 |
| CLVS@2011-11-16 | CLVS | 0.040% | -4.7% | 1867 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00777 | 140.1% | -1.0893% | 12.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00873 | 85.8% | 0.7493% | -8.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00200 | 281.1% | 0.5610% | -6.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00426 | 110.5% | -0.4705% | 5.5% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | -0.00834 | -48.6% | 0.4050% | -4.7% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00506 | 61.6% | 0.3119% | -3.6% |  |
| 2021-06-07 | IPOC@2020-06-12 | CLOV | 0.00871 | 32.4% | 0.2826% | -3.3% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.01330 | -21.1% | 0.2801% | -3.3% |  |
| 2017-11-02 | NTLA@2016-05-06 | NTLA | -0.01374 | -17.6% | 0.2411% | -2.8% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.00750 | -30.0% | -0.2250% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.37

- Top 1% of name-days: -74% of the gross P&L (13% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe -0.42 (return a year -1.31% against -1.22%).
- Against the market: long side -1.04% a year (Sharpe -0.63), short side -0.18% (Sharpe -0.10; positive = its names lagged the market); long share 85%. Raw: long 6.84%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 150% | -1.83% | -1.38 | 0.33 |
| mid | -11% | 0.14% | 0.10 | 0.34 |
| high | -39% | 0.48% | 0.38 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | -0.042% | 3.4% | 2319 |
| NVAX@2004-01-02 | NVAX | 0.042% | -3.4% | 923 |
| MBI@2004-01-02 | MBI | 0.042% | -3.4% | 2323 |
| ASPS@2009-08-10 | ASPS | 0.040% | -3.3% | 2027 |
| AVII@2004-01-02 | SRPT | -0.038% | 3.1% | 1952 |
| OCN@2004-01-02 | OCN | 0.037% | -3.0% | 1045 |
| FXCM@2010-12-02 | FXCM | 0.033% | -2.7% | 352 |
| KMRT@2004-01-02 | SHLD | 0.032% | -2.6% | 1408 |
| Z@2011-07-20 | Z | 0.031% | -2.5% | 2326 |
| GME@2004-01-02 | GME | 0.030% | -2.5% | 2154 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00113 | 230.9% | 0.2603% | -2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00131 | 171.6% | 0.2242% | -1.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00195 | 92.6% | -0.1804% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00085 | 193.5% | -0.1642% | 1.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00123 | 124.5% | -0.1530% | 1.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00141 | 108.0% | -0.1528% | 1.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00171 | -87.3% | 0.1497% | -1.2% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00050 | 295.4% | -0.1492% | 1.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00170 | 85.3% | 0.1454% | -1.2% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00232 | 61.6% | 0.1431% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.59 | -0.12 | -0.23 |

## Trials

Trials in this window, every evaluation counted: **25,804**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
