# r2_ea71_runup_reversal_into_release__off1530_ctrl

EA71 CONTROL: minus the industry-relative move from the close of t-1 to 15:30 of t over its 63-session std, on every name outside the expected windows W(2) of the next release and with no release known in t-4 .. t (plain off-event partial-day reversal); ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.32 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.84 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 13% / -3% |
| rank IC (1 session ahead), mean | 0.0068 |
| IC information ratio, annualised | 1.54 |
| IC t-stat (Newey-West, 10 lags) | 3.81 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0068 / 3.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.83 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.84 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -1.75 |
| annual return, net of 5 bps | -1.22% |
| daily turnover | 25.6% |
| cost-model cost a year | 8.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.39% / 0.87% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.49 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.66 | 0.28 |
| residual Sharpe after momentum and reversal | 0.32 | -0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.51 |
| rank IC x 100 | 0.68 | 0.73 |
| IC t-stat | 3.81 | 3.36 |
| P&L t-stat, gross, unsmoothed | 1.83 | 0.89 |
| Sharpe, gross, best-net half-life | 0.58 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.24 |
| best-net half-life | 20 | 40 |
| style R² | 0.69 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.81 | **0.32** | 0.03 | 0.78 | 0.56 |
| unsmoothed (h0) | 0.66 | 0.42 | 0.04 | 0.27 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.37 | 0.06 | -0.11 | 0.07 | 0.22 | -0.37 | -0.67 | -0.11 | -0.31 | 0.19 | 0.30 | 0.18 | 0.20 | -0.05 | 0.69 | -1.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.67 | 0.66 | -15.19% | 17.09% | 135.6% |
| 2 | -1.84 | 0.81 | -7.09% | 9.98% | 79.2% |
| 5 | -0.89 | 0.78 | -3.52% | 6.35% | 50.4% |
| 10 | -0.42 | 0.78 | -1.65% | 4.44% | 35.2% |
| 20 | -0.31 | 0.58 | -1.22% | 3.23% | 25.6% |
| 40 | -0.33 | 0.34 | -1.30% | 2.39% | 18.9% |
| 60 | -0.37 | 0.20 | -1.48% | 2.03% | 16.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.68 | -0.01 | -0.01 | 0.13 | -0.19 | -0.10 | -0.00 | 0.00 | -0.02 | -0.27 | -0.08 | 0.06 | 0.12 | 0.13 | -0.14 | -0.13 | 0.05 | 0.02 | -0.02 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 2.45 | -3.56 | 0.55 | -9.57 | 2.46 | 0.88 |
| 2013 | 0.50 | 1.23 | -5.04 | 0.83 | -10.18 | 0.44 | -1.29 |
| 2014 | 0.74 | -0.34 | -4.16 | 0.19 | -7.51 | -0.77 | -1.77 |
| 2015 | 1.08 | 1.40 | -2.22 | 1.47 | -5.29 | -0.61 | -1.57 |
| 2016 | 1.57 | 1.46 | -1.97 | 2.35 | -3.57 | 1.66 | 0.41 |
| 2017 | 1.13 | 0.72 | -4.34 | 1.46 | -7.55 | 0.70 | -0.85 |
| 2018 | 0.27 | 1.74 | -3.17 | 1.33 | -7.59 | -0.05 | -1.36 |
| 2019 | 0.23 | -0.50 | -4.46 | -0.61 | -8.36 | 1.76 | 0.40 |
| 2020 | 0.50 | 1.36 | 0.19 | 0.15 | -2.33 | 0.91 | 0.51 |
| 2021 | 0.81 | 0.35 | -1.66 | 0.71 | -3.38 | 0.48 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.81

- Top 1% of name-days: 34% of the gross P&L (13% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 3.16% against 3.13%).
- Against the market: long side 1.39% a year (Sharpe 0.67), short side 1.74% (Sharpe 0.91; positive = its names lagged the market); long share 44%. Raw: long 9.26%, short -6.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.72% | 1.20 | 0.33 |
| mid | 22% | 0.68% | 0.42 | 0.34 |
| high | 23% | 0.73% | 0.48 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALLK@2018-07-19 | ALLK | 0.042% | 1.3% | 566 |
| MGNX@2013-10-10 | MGNX | 0.034% | 1.1% | 1625 |
| ICPT@2012-10-11 | ICPT | -0.033% | -1.1% | 1902 |
| IPOA@2017-09-29 | SPCE | -0.033% | -1.0% | 511 |
| SEAS@2013-04-19 | SEAS | -0.031% | -1.0% | 1825 |
| EHTH@2006-10-13 | EHTH | -0.030% | -1.0% | 1679 |
| ZONA@2004-01-02 | RPRX | -0.029% | -0.9% | 651 |
| GGC@2004-01-02 |  | -0.028% | -0.9% | 1093 |
| INT@2004-01-02 | INT | 0.028% | 0.9% | 2345 |
| Z@2011-07-20 | Z | -0.027% | -0.9% | 2225 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00100 | 281.1% | -0.2822% | -0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00252 | 110.5% | 0.2789% | 0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00071 | 295.4% | 0.2110% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00128 | 130.4% | 0.1664% | 0.5% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00305 | 52.9% | 0.1613% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00128 | 119.6% | 0.1530% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1478% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00153 | 95.2% | -0.1461% | -0.5% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | 0.00262 | -55.6% | -0.1455% | -0.5% |  |
| 2019-10-29 | PCG@2004-01-02 | PCG | 0.00421 | 32.4% | 0.1361% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.66

- Top 1% of name-days: -15% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 2.19% against 2.15%).
- Against the market: long side 0.54% a year (Sharpe 0.30), short side 1.61% (Sharpe 0.94; positive = its names lagged the market); long share 25%. Raw: long 8.42%, short -6.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 103% | 2.20% | 1.69 | 0.33 |
| mid | 2% | 0.03% | 0.02 | 0.34 |
| high | -4% | -0.09% | -0.07 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | -0.058% | -2.7% | 1383 |
| ALLK@2018-07-19 | ALLK | 0.036% | 1.7% | 526 |
| NKTR@2004-01-02 | NKTR | 0.034% | 1.6% | 2187 |
| PRTA@2012-12-21 | PRTA | 0.033% | 1.5% | 1657 |
| SSYS@2004-01-02 | SSYS | 0.032% | 1.5% | 2193 |
| CRON@2018-02-27 | CRON | 0.031% | 1.5% | 608 |
| ICPT@2012-10-11 | ICPT | -0.031% | -1.4% | 1773 |
| MGNX@2013-10-10 | MGNX | 0.030% | 1.4% | 1513 |
| Z@2011-07-20 | Z | -0.029% | -1.4% | 2073 |
| PAAS@2004-01-02 | PAAS | 0.028% | 1.3% | 2231 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00121 | 171.6% | -0.2077% | -1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00067 | 281.1% | -0.1890% | -0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00168 | 110.5% | 0.1855% | 0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00154 | 108.0% | 0.1663% | 0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00054 | 295.4% | 0.1584% | 0.7% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00270 | 57.0% | 0.1539% | 0.7% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00220 | 68.1% | -0.1499% | -0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00154 | 95.2% | -0.1469% | -0.7% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00276 | 52.9% | 0.1463% | 0.7% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00255 | 53.7% | 0.1367% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.95 | 0.35 | 0.77 |

## Trials

Trials in this window, every evaluation counted: **69,876**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
