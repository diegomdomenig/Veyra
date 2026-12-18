# r2_sh4_svr_trend__s5

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (s, l) = (5, 63) (catalogue variant; the doubt clause's fast window).

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 11% / -5% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.76 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.99 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.98 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -1.30 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 7.6% |
| cost-model cost a year | 2.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.59 |
| residual Sharpe after momentum and reversal | 0.55 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.74 |
| rank IC x 100 | -0.04 | -0.03 |
| IC t-stat | -0.76 | -0.57 |
| P&L t-stat, gross, unsmoothed | 1.99 | 1.80 |
| Sharpe, gross, best-net half-life | 0.51 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.55** | 0.01 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.66 | 0.55 | 0.01 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.21 | -0.06 | 0.01 | 0.00 | 0.00 | 0.02 | -0.14 | -0.07 | 0.19 | -0.03 | -0.03 | -0.02 | -0.01 | 0.02 | 0.12 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.98 | 0.66 | -4.26% | 4.71% | 37.4% |
| 2 | -2.37 | 0.37 | -2.60% | 2.76% | 21.9% |
| 5 | -1.60 | 0.35 | -1.80% | 1.95% | 15.4% |
| 10 | -1.08 | 0.40 | -1.28% | 1.50% | 11.9% |
| 20 | -0.73 | 0.42 | -0.92% | 1.20% | 9.5% |
| 40 | -0.45 | 0.47 | -0.62% | 1.02% | 8.1% |
| 60 | -0.28 | 0.51 | -0.42% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.07 | -0.09 | -0.10 | -0.09 | -0.07 | -0.06 | -0.05 | -0.03 | 0.01 | 0.02 | 0.02 | 0.03 | 0.01 | 0.01 | -0.01 | -0.01 | -0.01 | 0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 0.94 | -4.87 | 0.94 | -4.87 | 0.77 | -0.17 |
| 2013 | 0.22 | 1.39 | -5.04 | 1.39 | -5.04 | 0.98 | -0.13 |
| 2014 | 0.40 | 2.30 | -2.57 | 2.30 | -2.57 | 0.97 | 0.27 |
| 2015 | 0.22 | 1.03 | -4.17 | 1.03 | -4.17 | -0.87 | -1.81 |
| 2016 | -0.06 | 1.63 | -3.23 | 1.63 | -3.23 | 0.96 | -0.01 |
| 2017 | 0.25 | 2.32 | -3.52 | 2.32 | -3.52 | 0.14 | -0.81 |
| 2018 | -0.37 | -0.11 | -4.76 | -0.11 | -4.76 | 1.04 | 0.15 |
| 2019 | -0.31 | -0.93 | -5.66 | -0.93 | -5.66 | 0.08 | -0.74 |
| 2020 | -0.25 | -0.28 | -3.30 | -0.28 | -3.30 | -0.05 | -0.59 |
| 2021 | -0.30 | -0.36 | -4.21 | -0.36 | -4.21 | 1.25 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: 36% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 0.87% against 0.70%).
- Against the market: long side 0.69% a year (Sharpe 1.17), short side 0.02% (Sharpe 0.03; positive = its names lagged the market); long share 98%. Raw: long 8.57%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.06% | -0.09 | 0.33 |
| mid | 41% | 0.29% | 0.41 | 0.34 |
| high | 68% | 0.48% | 0.85 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.039% | 5.5% | 2285 |
| HP@2004-01-02 | HP | 0.034% | 4.8% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.031% | -4.4% | 1742 |
| TCK@2006-06-29 | TECK | 0.030% | 4.3% | 2434 |
| AGIO@2013-07-24 | AGIO | 0.029% | 4.2% | 1868 |
| ZGNX@2010-11-23 | ZGNX | -0.029% | -4.2% | 1574 |
| LXU@2004-01-02 | LXU | -0.028% | -4.0% | 1592 |
| SNTA@2007-02-06 | MDGL | -0.027% | -3.9% | 1319 |
| CTMX@2015-10-08 | CTMX | -0.027% | -3.9% | 946 |
| TLRY@2018-07-19 | TLRY | -0.026% | -3.6% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00098 | 281.1% | -0.2769% | -3.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00097 | 230.9% | -0.2239% | -3.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00108 | 151.2% | -0.1632% | -2.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00101 | 146.0% | -0.1479% | -2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00076 | 193.5% | -0.1471% | -2.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00107 | 130.4% | -0.1391% | -2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00065 | 199.7% | -0.1307% | -1.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00097 | 134.8% | 0.1306% | 1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00089 | 145.0% | -0.1286% | -1.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00097 | 119.6% | -0.1159% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | 0.05 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **60,706**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
