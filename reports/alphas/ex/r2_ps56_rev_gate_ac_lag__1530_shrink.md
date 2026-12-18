# r2_ps56_rev_gate_ac_lag__1530_shrink

__1530 with rho_1 shrunk halfway to its industry median.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.19** |
| Sharpe, gross, unsmoothed | 1.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.34 / 1.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.19 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 13% / 12% / 16% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.92 |
| IC t-stat (Newey-West, 10 lags) | 5.78 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 5.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.94 |
| Sharpe, net of 5 bps/side, best-gross half-life | -10.76 |
| Sharpe, net, traded one session later | -1.25 |
| Sharpe, net of the cost model ($100M) | -3.56 |
| annual return, net of 5 bps | -1.58% |
| daily turnover | 18.3% |
| cost-model cost a year | 6.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.19 | 1.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.19 | 1.08 |
| residual Sharpe after momentum and reversal | 1.34 | 1.19 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 1.10 |
| rank IC x 100 | 0.32 | 0.37 |
| IC t-stat | 5.78 | 5.65 |
| P&L t-stat, gross, unsmoothed | 4.14 | 4.02 |
| Sharpe, gross, best-net half-life | 0.58 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.94 | -0.92 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.19 | **1.34** | -0.01 | -0.05 | 0.02 |
| unsmoothed (h0) | 1.19 | 1.34 | -0.01 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.01 | -0.03 | 0.06 | -0.01 | -0.03 | -0.14 | 0.05 | -0.02 | -0.06 | 0.01 | 0.03 | -0.01 | -0.01 | -0.00 | 0.05 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.76 | 1.19 | -14.46% | 15.81% | 125.5% |
| 2 | -6.61 | 0.61 | -9.61% | 10.25% | 81.3% |
| 5 | -4.73 | 0.36 | -6.77% | 7.04% | 55.9% |
| 10 | -3.31 | 0.41 | -4.78% | 5.12% | 40.7% |
| 20 | -2.11 | 0.51 | -3.18% | 3.70% | 29.4% |
| 40 | -1.27 | 0.58 | -2.03% | 2.71% | 21.5% |
| 60 | -0.94 | 0.58 | -1.58% | 2.30% | 18.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | -0.03 | -0.07 | -0.04 | -0.08 | -0.13 | 0.06 | -0.03 | 0.06 | -0.08 | 0.00 | -0.06 | 0.06 | 0.01 | 0.04 | -0.02 | 0.00 | 0.03 | 0.02 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 1.38 | -16.15 | 1.38 | -16.15 | 2.68 | 0.85 |
| 2013 | 0.48 | 2.61 | -15.47 | 2.61 | -15.47 | 0.80 | -1.51 |
| 2014 | 0.09 | 0.96 | -16.00 | 0.96 | -16.00 | 1.21 | -0.20 |
| 2015 | 0.29 | 2.19 | -13.99 | 2.19 | -13.99 | -0.10 | -1.85 |
| 2016 | 0.40 | 1.36 | -10.94 | 1.36 | -10.94 | 0.80 | -0.88 |
| 2017 | 0.21 | 0.14 | -17.73 | 0.14 | -17.73 | 0.28 | -1.71 |
| 2018 | 0.36 | 2.06 | -13.22 | 2.06 | -13.22 | 1.82 | -0.07 |
| 2019 | 0.43 | 1.86 | -13.54 | 1.86 | -13.54 | -0.36 | -1.76 |
| 2020 | 0.34 | 0.68 | -4.97 | 0.68 | -4.97 | 0.82 | -0.23 |
| 2021 | 0.22 | 1.06 | -11.02 | 1.06 | -11.02 | -1.09 | -2.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.19

- Top 1% of name-days: 13% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 1.49% against 1.60%).
- Against the market: long side 0.61% a year (Sharpe 0.81), short side 0.99% (Sharpe 1.24; positive = its names lagged the market); long share 38%. Raw: long 8.49%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 1.21% | 1.52 | 0.33 |
| mid | 28% | 0.45% | 0.60 | 0.33 |
| high | -3% | -0.05% | -0.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | 0.043% | 2.7% | 1383 |
| NLNK@2011-11-11 | NLNK | 0.036% | 2.3% | 1049 |
| PETD@2004-01-02 | PDCE | 0.036% | 2.2% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.033% | 2.1% | 1742 |
| AMC@2013-12-18 | AMC | -0.031% | -1.9% | 1491 |
| WATT@2014-03-28 | WATT | 0.029% | 1.8% | 669 |
| CD@2004-01-02 | CAR | 0.028% | 1.7% | 2517 |
| HLF@2004-12-16 | HLF | 0.027% | 1.7% | 2517 |
| SCL@2004-01-02 | SCL | 0.027% | 1.7% | 2517 |
| HTZ@2006-11-16 | HTZ | 0.027% | 1.7% | 2096 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00070 | 281.1% | 0.1957% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00106 | 171.6% | -0.1812% | -1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00132 | 134.8% | 0.1786% | 1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00096 | 168.1% | 0.1610% | 1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00065 | 199.7% | 0.1294% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00055 | 230.9% | 0.1263% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1210% | 0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00103 | 108.0% | 0.1108% | 0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00113 | 95.2% | -0.1075% | -0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00068 | 146.0% | -0.0999% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.31 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **67,083**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
