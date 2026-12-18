# r2_sh4_svr_trend__a42_ctrl

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; Control: -M_42(a), the level of SH12's abnormal short ratio over 42 sessions.

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.90 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 11% / -9% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.22 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 1.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.77 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.69 | 0.56 |
| residual Sharpe after momentum and reversal | 0.64 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.73 |
| rank IC x 100 | 0.07 | 0.05 |
| IC t-stat | 1.22 | 0.87 |
| P&L t-stat, gross, unsmoothed | 2.24 | 1.77 |
| Sharpe, gross, best-net half-life | 0.44 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.69 | **0.64** | -0.00 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.69 | 0.64 | -0.00 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.19 | -0.01 | -0.01 | 0.00 | 0.02 | 0.04 | -0.07 | -0.10 | 0.16 | -0.03 | -0.02 | -0.05 | -0.03 | 0.00 | 0.10 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.69 | -0.85% | 1.36% | 10.8% |
| 2 | -0.47 | 0.56 | -0.52% | 0.90% | 7.1% |
| 5 | -0.46 | 0.45 | -0.52% | 0.77% | 6.1% |
| 10 | -0.51 | 0.33 | -0.57% | 0.69% | 5.5% |
| 20 | -0.48 | 0.27 | -0.56% | 0.63% | 5.0% |
| 40 | -0.30 | 0.36 | -0.38% | 0.57% | 4.5% |
| 60 | -0.15 | 0.44 | -0.21% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.06 | 0.06 | 0.06 | 0.07 | 0.08 | 0.08 | 0.08 | 0.09 | 0.09 | 0.08 | 0.07 | 0.07 | 0.07 | 0.08 | 0.07 | 0.08 | 0.07 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | -0.02 | -1.94 | -0.02 | -1.94 | -0.09 | -0.76 |
| 2013 | 0.52 | 2.84 | 0.83 | 2.84 | 0.83 | -0.28 | -1.06 |
| 2014 | 0.54 | 2.26 | 0.48 | 2.26 | 0.48 | 0.59 | -0.03 |
| 2015 | 0.00 | 0.12 | -1.52 | 0.12 | -1.52 | -1.38 | -2.03 |
| 2016 | 0.03 | 1.02 | -0.53 | 1.02 | -0.53 | 2.08 | 1.42 |
| 2017 | -0.05 | 0.99 | -0.75 | 0.99 | -0.75 | 0.16 | -0.52 |
| 2018 | 0.04 | 0.85 | -0.66 | 0.85 | -0.66 | 1.39 | 0.69 |
| 2019 | -0.14 | -1.32 | -2.74 | -1.32 | -2.74 | 0.20 | -0.42 |
| 2020 | -0.04 | 0.59 | -0.35 | 0.59 | -0.35 | -0.01 | -0.43 |
| 2021 | 0.00 | 0.44 | -0.71 | 0.44 | -0.71 | 1.66 | 1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.69

- Top 1% of name-days: 11% of the gross P&L (11% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 0.98% against 0.76%).
- Against the market: long side 0.52% a year (Sharpe 0.84), short side 0.24% (Sharpe 0.39; positive = its names lagged the market); long share 68%. Raw: long 8.39%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.05% | -0.07 | 0.33 |
| mid | 45% | 0.35% | 0.49 | 0.34 |
| high | 61% | 0.47% | 0.78 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.044% | -5.8% | 1574 |
| CLR@2007-05-15 | CLR | -0.036% | -4.7% | 2517 |
| GME@2004-01-02 | GME | 0.033% | 4.3% | 2285 |
| AGIO@2013-07-24 | AGIO | 0.030% | 3.9% | 1868 |
| DERM@2014-10-03 |  | 0.030% | 3.9% | 755 |
| AVII@2004-01-02 | SRPT | -0.029% | -3.8% | 2328 |
| APA@2004-01-02 | APA | -0.025% | -3.3% | 2496 |
| PLT@2004-01-02 | POLY | 0.025% | 3.3% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.025% | -3.2% | 1742 |
| EAT@2004-01-02 | EAT | -0.024% | -3.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00106 | 193.5% | -0.2047% | -2.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00072 | 281.1% | -0.2038% | -2.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00086 | 172.2% | -0.1487% | -2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00100 | 146.0% | -0.1462% | -1.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00111 | 120.1% | -0.1338% | -1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00098 | 134.8% | 0.1321% | 1.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00091 | 140.1% | -0.1277% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00055 | 230.9% | -0.1271% | -1.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00063 | 199.7% | -0.1252% | -1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00093 | 130.4% | -0.1217% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.11 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **61,364**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
