# r2_sh4_svr_trend__s5_vwx

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (5, 63), volume-weighted short window, the earnings-reaction days out.

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.06** |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.96 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.25 / 1.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 0.92 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.82 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 7.4% |
| cost-model cost a year | 2.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / 0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 1.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.06 | 1.05 |
| residual Sharpe after momentum and reversal | 0.96 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 1.20 |
| rank IC x 100 | 0.05 | 0.07 |
| IC t-stat | 0.92 | 1.20 |
| P&L t-stat, gross, unsmoothed | 3.13 | 3.17 |
| Sharpe, gross, best-net half-life | 0.66 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.06 | **0.96** | 0.00 | 0.04 | 0.02 |
| unsmoothed (h0) | 1.06 | 0.96 | 0.00 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.17 | -0.14 | -0.01 | 0.04 | -0.16 | -0.02 | -0.14 | -0.04 | 0.20 | -0.02 | -0.02 | 0.03 | -0.00 | -0.04 | 0.12 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.82 | 1.06 | -4.23% | 5.16% | 41.0% |
| 2 | -2.33 | 0.76 | -2.50% | 3.07% | 24.4% |
| 5 | -1.23 | 0.71 | -1.38% | 1.94% | 15.4% |
| 10 | -0.77 | 0.71 | -0.91% | 1.49% | 11.8% |
| 20 | -0.49 | 0.67 | -0.61% | 1.20% | 9.5% |
| 40 | -0.25 | 0.67 | -0.34% | 1.01% | 8.0% |
| 60 | -0.13 | 0.66 | -0.20% | 0.94% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.04 | 0.01 | 0.00 | 0.01 | 0.02 | 0.02 | 0.01 | 0.03 | 0.05 | 0.06 | 0.06 | 0.05 | 0.04 | 0.06 | 0.05 | 0.03 | 0.03 | 0.04 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | 1.72 | -3.71 | 1.72 | -3.71 | 1.42 | 0.56 |
| 2013 | 0.31 | 2.19 | -4.50 | 2.19 | -4.50 | 1.16 | 0.09 |
| 2014 | 0.45 | 2.62 | -2.55 | 2.62 | -2.55 | 1.13 | 0.36 |
| 2015 | 0.39 | 2.20 | -3.42 | 2.20 | -3.42 | -0.33 | -1.23 |
| 2016 | -0.02 | 1.79 | -3.47 | 1.79 | -3.47 | 0.96 | -0.02 |
| 2017 | 0.20 | 1.75 | -4.22 | 1.75 | -4.22 | 0.47 | -0.49 |
| 2018 | -0.27 | 0.12 | -4.73 | 0.12 | -4.73 | 1.18 | 0.28 |
| 2019 | -0.22 | -0.28 | -5.25 | -0.28 | -5.25 | 0.61 | -0.20 |
| 2020 | -0.12 | 0.14 | -3.15 | 0.14 | -3.15 | -0.33 | -0.91 |
| 2021 | -0.19 | -0.19 | -4.34 | -0.19 | -4.34 | 0.91 | 0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.06

- Top 1% of name-days: 19% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 1.31% against 1.18%).
- Against the market: long side 0.86% a year (Sharpe 1.31), short side 0.32% (Sharpe 0.47; positive = its names lagged the market); long share 73%. Raw: long 8.74%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.23% | 0.32 | 0.33 |
| mid | 32% | 0.38% | 0.53 | 0.34 |
| high | 48% | 0.57% | 0.97 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXU@2004-01-02 | LXU | -0.038% | -3.3% | 1472 |
| GME@2004-01-02 | GME | 0.036% | 3.1% | 2120 |
| HP@2004-01-02 | HP | 0.036% | 3.0% | 2317 |
| MGNX@2013-10-10 | MGNX | -0.035% | -2.9% | 1602 |
| SNTA@2007-02-06 | MDGL | -0.032% | -2.7% | 1209 |
| CTMX@2015-10-08 | CTMX | -0.031% | -2.6% | 871 |
| TCK@2006-06-29 | TECK | 0.030% | 2.6% | 2434 |
| ZGNX@2010-11-23 | ZGNX | -0.029% | -2.5% | 1449 |
| WNC@2004-01-02 | WNC | 0.026% | 2.2% | 2337 |
| GEB@2004-01-02 | INO | 0.026% | 2.2% | 1200 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00119 | 230.9% | -0.2749% | -2.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00095 | 281.1% | -0.2670% | -2.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00087 | 199.7% | -0.1746% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00086 | 193.5% | -0.1659% | -1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00106 | 146.0% | -0.1545% | -1.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00101 | 151.2% | -0.1533% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00098 | 145.0% | -0.1421% | -1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00109 | 130.0% | -0.1412% | -1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00103 | 130.4% | -0.1349% | -1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00094 | 134.8% | 0.1274% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.10 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **62,064**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
