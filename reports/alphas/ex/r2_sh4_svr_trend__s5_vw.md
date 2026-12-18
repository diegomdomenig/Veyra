# r2_sh4_svr_trend__s5_vw

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (5, 63), the short window's mean is the volume-weighted Q_5.

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.15 / 1.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 11% / 1% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.68 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.87 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -1.24 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 7.5% |
| cost-model cost a year | 2.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.91 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.98 | 0.91 |
| residual Sharpe after momentum and reversal | 0.89 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 1.05 |
| rank IC x 100 | 0.04 | 0.05 |
| IC t-stat | 0.68 | 0.77 |
| P&L t-stat, gross, unsmoothed | 2.96 | 2.78 |
| Sharpe, gross, best-net half-life | 0.60 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.98 | **0.89** | 0.00 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.98 | 0.89 | 0.00 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.20 | -0.15 | 0.00 | 0.04 | -0.17 | 0.00 | -0.14 | -0.03 | 0.22 | -0.03 | -0.03 | 0.02 | -0.01 | -0.02 | 0.14 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.87 | 0.98 | -4.06% | 4.84% | 38.4% |
| 2 | -2.21 | 0.67 | -2.38% | 2.85% | 22.6% |
| 5 | -1.41 | 0.61 | -1.58% | 2.01% | 16.0% |
| 10 | -0.91 | 0.62 | -1.07% | 1.54% | 12.2% |
| 20 | -0.61 | 0.57 | -0.76% | 1.22% | 9.7% |
| 40 | -0.36 | 0.57 | -0.49% | 1.02% | 8.1% |
| 60 | -0.20 | 0.60 | -0.29% | 0.94% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.00 | -0.02 | -0.03 | -0.01 | 0.00 | 0.01 | -0.01 | 0.01 | 0.03 | 0.04 | 0.05 | 0.05 | 0.03 | 0.04 | 0.03 | 0.01 | 0.03 | 0.04 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 1.36 | -4.32 | 1.36 | -4.32 | 1.34 | 0.45 |
| 2013 | 0.33 | 2.14 | -4.66 | 2.14 | -4.66 | 1.15 | 0.06 |
| 2014 | 0.43 | 2.55 | -2.59 | 2.55 | -2.59 | 1.24 | 0.47 |
| 2015 | 0.30 | 1.82 | -3.68 | 1.82 | -3.68 | -0.34 | -1.25 |
| 2016 | 0.03 | 2.17 | -2.90 | 2.17 | -2.90 | 1.00 | 0.03 |
| 2017 | 0.27 | 2.06 | -3.84 | 2.06 | -3.84 | 0.30 | -0.66 |
| 2018 | -0.35 | -0.29 | -5.11 | -0.29 | -5.11 | 1.01 | 0.10 |
| 2019 | -0.16 | 0.07 | -4.95 | 0.07 | -4.95 | 0.67 | -0.12 |
| 2020 | -0.20 | -0.11 | -3.34 | -0.11 | -3.34 | -0.45 | -1.03 |
| 2021 | -0.24 | -0.40 | -4.42 | -0.40 | -4.42 | 0.72 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.98

- Top 1% of name-days: 24% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 1.16% against 1.03%).
- Against the market: long side 0.86% a year (Sharpe 1.47), short side 0.17% (Sharpe 0.30; positive = its names lagged the market); long share 83%. Raw: long 8.74%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.20% | 0.30 | 0.33 |
| mid | 32% | 0.33% | 0.48 | 0.34 |
| high | 48% | 0.49% | 0.89 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.034% | 3.3% | 2285 |
| CTMX@2015-10-08 | CTMX | -0.031% | -3.0% | 946 |
| HP@2004-01-02 | HP | 0.031% | 3.0% | 2517 |
| TCK@2006-06-29 | TECK | 0.029% | 2.8% | 2434 |
| LXU@2004-01-02 | LXU | -0.028% | -2.7% | 1592 |
| IIVI@2004-01-02 | IIVI | 0.028% | 2.7% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.028% | -2.7% | 1742 |
| ZGNX@2010-11-23 | ZGNX | -0.026% | -2.5% | 1574 |
| SNTA@2007-02-06 | MDGL | -0.026% | -2.5% | 1319 |
| GEB@2004-01-02 | INO | 0.025% | 2.4% | 1305 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00096 | 281.1% | -0.2700% | -2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 230.9% | -0.2265% | -2.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00081 | 199.7% | -0.1613% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00076 | 193.5% | -0.1476% | -1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00097 | 151.2% | -0.1468% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00099 | 145.0% | -0.1433% | -1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00098 | 146.0% | -0.1429% | -1.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00101 | 119.6% | -0.1213% | -1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00091 | 130.4% | -0.1185% | -1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00088 | 130.0% | -0.1140% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.11 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **61,476**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
