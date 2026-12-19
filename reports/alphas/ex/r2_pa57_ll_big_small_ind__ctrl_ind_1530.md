# r2_pa57_ll_big_small_ind__ctrl_ind_1530

Control (rx_stat_lagbeta_ind's closest decision-1 form): the industry equal-weighted aggregate of t-1 plus close of t-1 to 15:30 of t, every name scored.

Family PX-A, catalogue idea PA57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.85 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.89 |
| IC t-stat (Newey-West, 10 lags) | 2.67 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 2.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.85 |
| Sharpe, net, traded one session later | -1.35 |
| Sharpe, net of the cost model ($100M) | -3.33 |
| annual return, net of 5 bps | -1.79% |
| daily turnover | 12.2% |
| cost-model cost a year | 4.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.53% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.88 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.75 | 0.88 |
| residual Sharpe after momentum and reversal | 0.85 | 1.00 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.94 |
| rank IC x 100 | 0.15 | 0.18 |
| IC t-stat | 2.67 | 2.92 |
| P&L t-stat, gross, unsmoothed | 2.40 | 2.85 |
| Sharpe, gross, best-net half-life | -0.01 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.29 | -1.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.75 | **0.85** | -0.01 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.75 | 0.85 | -0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | -0.00 | -0.02 | 0.05 | -0.03 | 0.22 | 0.03 | 0.08 | 0.06 | -0.10 | -0.12 | -0.09 | -0.08 | 0.08 | 0.07 | -1.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.85 | 0.75 | -10.22% | 10.83% | 85.9% |
| 2 | -5.60 | 0.57 | -6.94% | 7.40% | 58.7% |
| 5 | -4.04 | 0.20 | -5.08% | 5.07% | 40.3% |
| 10 | -3.00 | 0.07 | -3.82% | 3.65% | 29.0% |
| 20 | -2.19 | 0.00 | -2.84% | 2.59% | 20.6% |
| 40 | -1.59 | -0.04 | -2.14% | 1.84% | 14.6% |
| 60 | -1.29 | -0.01 | -1.79% | 1.53% | 12.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.03 | -0.01 | 0.02 | -0.03 | -0.08 | -0.03 | -0.07 | -0.06 | -0.00 | 0.04 | -0.04 | -0.10 | -0.04 | 0.13 | 0.09 | -0.02 | -0.06 | -0.04 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 0.50 | -10.52 | 0.50 | -10.52 | 0.64 | -0.76 |
| 2013 | 0.27 | 0.76 | -11.88 | 0.76 | -11.88 | 0.11 | -1.60 |
| 2014 | 0.04 | 0.56 | -10.57 | 0.56 | -10.57 | -1.91 | -3.49 |
| 2015 | 0.11 | 1.14 | -8.77 | 1.14 | -8.77 | -1.31 | -2.34 |
| 2016 | 0.22 | 0.39 | -8.62 | 0.39 | -8.62 | -0.14 | -1.58 |
| 2017 | 0.35 | 1.02 | -10.64 | 1.02 | -10.64 | 1.02 | -0.26 |
| 2018 | 0.05 | 0.85 | -9.41 | 0.85 | -9.41 | 0.36 | -0.96 |
| 2019 | 0.05 | 1.56 | -8.72 | 1.56 | -8.72 | 0.52 | -0.80 |
| 2020 | 0.09 | 0.79 | -5.43 | 0.79 | -5.43 | 0.33 | -0.58 |
| 2021 | 0.12 | 0.17 | -9.30 | 0.17 | -9.30 | 0.18 | -1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.75

- Top 1% of name-days: 4% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 0.87% against 0.86%).
- Against the market: long side 0.73% a year (Sharpe 0.79), short side 0.13% (Sharpe 0.14; positive = its names lagged the market); long share 85%. Raw: long 8.61%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.24% | 0.30 | 0.33 |
| mid | 70% | 0.60% | 0.77 | 0.33 |
| high | 2% | 0.02% | 0.03 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | 0.047% | 5.5% | 2048 |
| HZNP@2011-07-28 | HZNP | 0.034% | 4.0% | 1861 |
| AVII@2004-01-02 | SRPT | -0.033% | -3.8% | 2196 |
| OMI@2004-01-02 | OMI | -0.032% | -3.7% | 2240 |
| BONT@2004-01-02 | BONT | 0.031% | 3.6% | 500 |
| CIR@2004-01-02 | CIR | -0.029% | -3.4% | 2454 |
| DVN@2004-01-02 | DVN | -0.029% | -3.3% | 2517 |
| ANK@2004-01-02 | ATNI | 0.029% | 3.3% | 2304 |
| CVI@2007-10-23 | CVI | -0.028% | -3.3% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.028% | 3.3% | 2203 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00129 | 230.9% | 0.2987% | 3.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00112 | 130.4% | -0.1458% | -1.7% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00162 | 86.9% | -0.1404% | -1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00102 | 130.0% | 0.1323% | 1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00075 | 168.1% | -0.1257% | -1.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00139 | 88.3% | 0.1227% | 1.4% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | -0.00196 | -62.3% | 0.1218% | 1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00083 | 146.0% | 0.1208% | 1.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00116 | 101.1% | -0.1177% | -1.4% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00139 | 84.2% | -0.1167% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.16 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **86,683**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
