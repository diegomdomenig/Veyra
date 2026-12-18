# r2_sh4_svr_trend__s5_xeaq

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (5, 63), q* without the earnings-reaction days.

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.82 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.11 / 1.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 12% / 7% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.04 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.72 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 7.5% |
| cost-model cost a year | 2.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.87 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.87 |
| residual Sharpe after momentum and reversal | 0.82 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 1.03 |
| rank IC x 100 | -0.00 | 0.01 |
| IC t-stat | -0.04 | 0.19 |
| P&L t-stat, gross, unsmoothed | 2.73 | 2.66 |
| Sharpe, gross, best-net half-life | 0.63 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.82** | 0.01 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.92 | 0.82 | 0.01 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.18 | -0.04 | 0.00 | 0.01 | 0.01 | -0.01 | -0.14 | -0.08 | 0.17 | -0.01 | -0.02 | -0.01 | -0.01 | 0.00 | 0.10 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.72 | 0.92 | -4.30% | 5.12% | 40.6% |
| 2 | -2.42 | 0.54 | -2.68% | 3.02% | 24.0% |
| 5 | -1.35 | 0.49 | -1.53% | 1.84% | 14.6% |
| 10 | -0.89 | 0.53 | -1.06% | 1.43% | 11.3% |
| 20 | -0.56 | 0.57 | -0.70% | 1.16% | 9.2% |
| 40 | -0.29 | 0.61 | -0.41% | 1.00% | 8.0% |
| 60 | -0.15 | 0.63 | -0.23% | 0.94% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.04 | -0.05 | -0.07 | -0.08 | -0.07 | -0.04 | -0.02 | 0.01 | 0.04 | 0.03 | 0.04 | 0.04 | 0.03 | 0.03 | 0.00 | -0.01 | -0.01 | 0.01 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 1.36 | -4.13 | 1.36 | -4.13 | 0.96 | 0.06 |
| 2013 | 0.28 | 1.92 | -4.40 | 1.92 | -4.40 | 1.11 | 0.03 |
| 2014 | 0.38 | 2.24 | -2.64 | 2.24 | -2.64 | 0.81 | 0.13 |
| 2015 | 0.31 | 1.40 | -3.84 | 1.40 | -3.84 | -0.81 | -1.72 |
| 2016 | -0.10 | 1.36 | -3.62 | 1.36 | -3.62 | 0.98 | -0.01 |
| 2017 | 0.19 | 1.99 | -3.66 | 1.99 | -3.66 | 0.36 | -0.58 |
| 2018 | -0.29 | 0.45 | -4.09 | 0.45 | -4.09 | 1.19 | 0.31 |
| 2019 | -0.27 | -0.67 | -5.20 | -0.67 | -5.20 | 0.21 | -0.61 |
| 2020 | -0.13 | 0.30 | -2.86 | 0.30 | -2.86 | 0.10 | -0.46 |
| 2021 | -0.22 | 0.02 | -3.89 | 0.02 | -3.89 | 1.53 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: 31% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 1.23% against 1.07%).
- Against the market: long side 0.74% a year (Sharpe 1.03), short side 0.33% (Sharpe 0.43; positive = its names lagged the market); long share 70%. Raw: long 8.62%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.05% | 0.07 | 0.33 |
| mid | 29% | 0.31% | 0.42 | 0.34 |
| high | 66% | 0.71% | 1.13 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.043% | 4.0% | 2054 |
| HP@2004-01-02 | HP | 0.041% | 3.8% | 2237 |
| MGNX@2013-10-10 | MGNX | -0.040% | -3.8% | 1546 |
| TCK@2006-06-29 | TECK | 0.035% | 3.3% | 2434 |
| LXU@2004-01-02 | LXU | -0.032% | -3.0% | 1424 |
| SNTA@2007-02-06 | MDGL | -0.031% | -2.9% | 1165 |
| PRTA@2012-12-21 | PRTA | 0.031% | 2.9% | 1701 |
| ZGNX@2010-11-23 | ZGNX | -0.029% | -2.7% | 1399 |
| IIVI@2004-01-02 | IIVI | 0.028% | 2.6% | 2237 |
| WNC@2004-01-02 | WNC | 0.028% | 2.6% | 2265 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00136 | 230.9% | -0.3146% | -2.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00098 | 281.1% | -0.2762% | -2.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00136 | 130.4% | -0.1775% | -1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00113 | 151.2% | -0.1713% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00088 | 193.5% | -0.1699% | -1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00110 | 146.0% | -0.1608% | -1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00122 | 130.0% | -0.1588% | -1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00109 | 134.8% | 0.1471% | 1.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00073 | 199.7% | -0.1452% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00087 | 145.0% | -0.1264% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.02 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **60,930**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
