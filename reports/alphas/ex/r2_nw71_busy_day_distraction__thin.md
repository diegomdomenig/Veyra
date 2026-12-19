# r2_nw71_busy_day_distraction__thin

Thin days: z[k] on events of sessions whose universe dollar volume is in the bottom decile of the trailing 252 sessions (variant e).

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.03** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.02 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.02 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 22% / -300% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.16 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.03 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 3.7% |
| cost-model cost a year | 3.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.08% / 0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 15% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.25.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | 0.07 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | -0.01 | 0.07 |
| residual Sharpe after momentum and reversal | 0.02 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | 0.03 |
| rank IC x 100 | -0.02 | -0.01 |
| IC t-stat | -0.16 | -0.13 |
| P&L t-stat, gross, unsmoothed | -0.03 | 0.22 |
| Sharpe, gross, best-net half-life | 0.01 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.16 |
| best-net half-life | 20 | 0 |
| style R² | 0.01 | 0.00 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.03 | **0.02** | 0.05 | -0.01 | 0.00 |
| unsmoothed (h0) | -0.01 | 0.01 | -0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | 0.04 | 0.02 | 0.00 | 0.01 | 0.01 | 0.02 | -0.00 | -0.01 | -0.00 | -0.01 | -0.04 | -0.01 | 0.01 | 0.01 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | -0.01 | -0.98% | 0.91% | 7.3% |
| 2 | -0.29 | -0.10 | -1.13% | 0.67% | 5.3% |
| 5 | -0.25 | -0.10 | -1.03% | 0.57% | 4.5% |
| 10 | -0.34 | -0.20 | -1.44% | 0.51% | 4.1% |
| 20 | -0.11 | 0.01 | -0.52% | 0.46% | 3.7% |
| 40 | -0.11 | 0.03 | -0.44% | 0.41% | 3.3% |
| 60 | -0.33 | -0.18 | -1.33% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.01 | -0.06 | -0.14 | -0.05 | -0.08 | -0.05 | -0.24 | -0.10 | -0.04 | -0.07 | -0.05 | 0.11 | 0.14 | 0.02 | 0.14 | 0.24 | 0.18 | 0.14 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.17 | -0.08 | 0.53 | 0.06 | -0.09 | -0.32 |
| 2013 | 0.26 | -0.47 | -0.68 | -0.70 | -1.28 | -1.47 | -1.60 |
| 2014 | -0.81 | -1.25 | -1.37 | -0.85 | -1.08 | -1.06 | -1.17 |
| 2015 | 0.17 | -0.07 | -0.23 | -1.10 | -1.23 | -0.13 | -0.24 |
| 2016 | -0.10 | -0.18 | -0.36 | 0.12 | -0.29 | -0.01 | -0.18 |
| 2017 | 0.64 | 1.40 | 1.26 | 1.32 | 0.98 | 1.84 | 1.68 |
| 2018 | -0.18 | 0.97 | 0.89 | 0.43 | 0.35 | 1.91 | 1.87 |
| 2019 | -0.05 | 0.71 | 0.48 | 1.40 | 0.99 | 0.47 | 0.23 |
| 2020 | nan | 1.55 | 1.46 | n/a | n/a | n/a | n/a |
| 2021 | -0.08 | -1.04 | -1.13 | -1.76 | -1.90 | -1.44 | -1.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.03

- Top 1% of name-days: 11% of the gross P&L (22% of the absolute contributions); top 10 names: -300%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.09% against 0.13%).
- Against the market: long side -0.21% a year (Sharpe -0.06), short side 0.37% (Sharpe 0.11; positive = its names lagged the market); long share -131%. Raw: long 4.51%, short -4.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -277% | -0.37% | -0.17 | 0.14 |
| mid | 469% | 0.62% | 0.20 | 0.21 |
| high | -91% | -0.12% | -0.06 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | -0.422% | -319.2% | 432 |
| MYGN@2004-01-02 | MYGN | -0.394% | -297.7% | 306 |
| ZONA@2004-01-02 | RPRX | -0.281% | -212.7% | 172 |
| UTHR@2004-01-02 | UTHR | 0.259% | 196.1% | 797 |
| ATRA@2014-10-16 | ATRA | 0.251% | 189.5% | 368 |
| QDEL@2004-01-02 | QDEL | -0.231% | -174.3% | 88 |
| ADMS@2014-04-10 | ADMS | 0.227% | 171.8% | 392 |
| VVUS@2004-01-02 | VVUS | 0.225% | 170.0% | 287 |
| TDSC@2004-01-02 | DDD | -0.182% | -137.6% | 704 |
| RPTP@2009-10-27 | RPTP | 0.151% | 114.3% | 94 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-11-07 | ZONA@2004-01-02 | RPRX | 0.04527 | 56.9% | 2.5760% | 195.0% |  |
| 2017-11-15 | ACOR@2006-02-10 | ACOR | -0.05516 | -39.7% | 2.1906% | 165.8% |  |
| 2014-10-17 | ZONA@2004-01-02 | RPRX | 0.04680 | -40.0% | -1.8703% | -141.6% |  |
| 2021-12-13 | ALLO@2018-10-11 | ALLO | -0.08410 | -21.7% | 1.8284% | 138.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.01666 | 88.3% | -1.4719% | -111.4% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.01653 | 77.5% | 1.2819% | 97.0% |  |
| 2015-08-19 | OMER@2009-10-08 | OMER | 0.12362 | -10.0% | -1.2396% | -93.8% |  |
| 2018-05-04 | PTLA@2013-05-22 | PTLA | -0.04465 | 25.6% | -1.1446% | -86.6% |  |
| 2017-02-21 | AMPH@2014-06-25 | AMPH | -0.04973 | -22.8% | 1.1351% | 85.9% |  |
| 2018-03-01 | PTLA@2013-05-22 | PTLA | -0.04159 | -25.4% | 1.0574% | 80.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: 2943% of the gross P&L (18% of the absolute contributions); top 10 names: 2704%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.16% against -0.03%).
- Against the market: long side -0.22% a year (Sharpe -0.07), short side 0.20% (Sharpe 0.07; positive = its names lagged the market); long share 1172%. Raw: long 0.78%, short -0.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | -0.01% | -0.00 | 0.03 |
| mid | -1669% | 0.45% | 0.15 | 0.05 |
| high | 1747% | -0.47% | -0.26 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.506% | -1860.9% | 14 |
| OMER@2009-10-08 | OMER | -0.488% | 1796.0% | 10 |
| HRTX@2014-01-23 | HRTX | -0.447% | 1646.6% | 14 |
| ADXS@2013-10-17 | ADXS | -0.350% | 1289.9% | 34 |
| AVII@2004-01-02 | SRPT | 0.338% | -1245.7% | 55 |
| ALLO@2018-10-11 | ALLO | -0.270% | 994.2% | 9 |
| BBIO@2019-06-27 | BBIO | -0.251% | 925.3% | 2 |
| ATRA@2014-10-16 | ATRA | 0.248% | -912.3% | 17 |
| ONXX@2004-01-02 | ONXX | -0.238% | 874.8% | 10 |
| ACTY@2004-02-05 | PEIX | 0.218% | -804.2% | 5 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.06306 | 57.0% | 3.5941% | -1324.6% |  |
| 2015-09-28 | HRTX@2014-01-23 | HRTX | 0.13570 | -23.5% | -3.1880% | 1174.9% |  |
| 2021-10-13 | ALLO@2018-10-11 | ALLO | -0.15013 | 18.7% | -2.8058% | 1034.1% |  |
| 2016-08-02 | ADXS@2013-10-17 | ADXS | -0.07432 | 30.8% | -2.2902% | 844.0% |  |
| 2015-09-30 | HRTX@2014-01-23 | HRTX | 0.15494 | 14.3% | 2.2218% | -818.8% |  |
| 2015-09-25 | HRTX@2014-01-23 | HRTX | 0.12743 | -17.2% | -2.1948% | 808.9% |  |
| 2021-12-31 | BBIO@2019-06-27 | BBIO | -0.13930 | 14.6% | -2.0393% | 751.6% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | -0.04728 | 43.1% | -2.0364% | 750.5% |  |
| 2015-01-06 | ACTY@2004-02-05 | PEIX | -0.13548 | -13.7% | 1.8511% | -682.2% |  |
| 2015-01-12 | ACTY@2004-02-05 | PEIX | -0.13755 | -11.0% | 1.5106% | -556.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.48 | 0.32 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **81,125**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
