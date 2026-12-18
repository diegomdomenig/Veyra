# r2_ps56_rev_gate_ac_lag__1530

z of close(t-1) -> 15:30(t) times clip(rho_1)/0.3, rho_1 on full bars to t-1: the 15:30 form, where the return earned is one day after the signal bar.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.38 / 1.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.24 / 1.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8% / 12% / 17% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 2.05 |
| IC t-stat (Newey-West, 10 lags) | 6.41 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 6.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -11.79 |
| Sharpe, net, traded one session later | -1.40 |
| Sharpe, net of the cost model ($100M) | -3.87 |
| annual return, net of 5 bps | -1.72% |
| daily turnover | 18.2% |
| cost-model cost a year | 6.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 1.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.22 | 1.19 |
| residual Sharpe after momentum and reversal | 1.38 | 1.30 |
| Sharpe, gross, returns clipped at ±30% | 1.24 | 1.21 |
| rank IC x 100 | 0.30 | 0.34 |
| IC t-stat | 6.41 | 6.56 |
| P&L t-stat, gross, unsmoothed | 4.45 | 4.57 |
| Sharpe, gross, best-net half-life | 0.52 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.09 | -1.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.22 | **1.38** | -0.00 | -0.06 | 0.03 |
| unsmoothed (h0) | 1.22 | 1.38 | -0.00 | -0.06 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.05 | -0.03 | 0.05 | -0.01 | -0.05 | 0.00 | 0.06 | 0.03 | -0.01 | -0.04 | -0.02 | -0.03 | -0.05 | 0.04 | 0.02 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.79 | 1.22 | -14.53% | 15.78% | 125.3% |
| 2 | -7.43 | 0.52 | -9.82% | 10.26% | 81.4% |
| 5 | -5.44 | 0.21 | -7.03% | 7.05% | 56.0% |
| 10 | -3.88 | 0.23 | -5.07% | 5.13% | 40.7% |
| 20 | -2.50 | 0.38 | -3.43% | 3.70% | 29.4% |
| 40 | -1.49 | 0.50 | -2.22% | 2.71% | 21.5% |
| 60 | -1.09 | 0.52 | -1.72% | 2.30% | 18.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | -0.04 | -0.06 | -0.04 | -0.06 | -0.09 | 0.05 | -0.03 | 0.06 | -0.06 | 0.01 | -0.07 | 0.05 | -0.01 | 0.04 | -0.01 | -0.02 | 0.02 | 0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 1.17 | -16.96 | 1.17 | -16.96 | 2.34 | 0.47 |
| 2013 | 0.58 | 3.40 | -16.51 | 3.40 | -16.51 | 1.02 | -1.36 |
| 2014 | 0.14 | 1.56 | -16.08 | 1.56 | -16.08 | 1.34 | -0.04 |
| 2015 | 0.24 | 2.10 | -15.46 | 2.10 | -15.46 | 0.61 | -1.23 |
| 2016 | 0.27 | 1.00 | -13.37 | 1.00 | -13.37 | 0.49 | -1.33 |
| 2017 | 0.16 | 0.03 | -19.28 | 0.03 | -19.28 | 0.31 | -1.80 |
| 2018 | 0.24 | 1.38 | -15.14 | 1.38 | -15.14 | 1.87 | -0.24 |
| 2019 | 0.47 | 2.72 | -13.69 | 2.72 | -13.69 | -0.57 | -1.99 |
| 2020 | 0.32 | 0.62 | -5.49 | 0.62 | -5.49 | 0.67 | -0.46 |
| 2021 | 0.18 | 1.06 | -12.63 | 1.06 | -12.63 | -1.69 | -3.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.22

- Top 1% of name-days: 8% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 1.40% against 1.51%).
- Against the market: long side 0.52% a year (Sharpe 0.75), short side 0.99% (Sharpe 1.36; positive = its names lagged the market); long share 34%. Raw: long 8.40%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 1.14% | 1.51 | 0.33 |
| mid | 28% | 0.42% | 0.59 | 0.33 |
| high | -4% | -0.06% | -0.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | 0.039% | 2.6% | 1383 |
| NLNK@2011-11-11 | NLNK | 0.036% | 2.4% | 1049 |
| PETD@2004-01-02 | PDCE | 0.035% | 2.3% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.034% | 2.3% | 1742 |
| AVII@2004-01-02 | SRPT | 0.031% | 2.1% | 2327 |
| PENN@2004-01-02 | PENN | 0.029% | 1.9% | 2517 |
| SWIR@2004-01-02 | SWIR | -0.028% | -1.9% | 1870 |
| WATT@2014-03-28 | WATT | 0.028% | 1.8% | 669 |
| OVAS@2013-04-30 | OVAS | 0.026% | 1.7% | 463 |
| NNBR@2004-02-06 | NNBR | 0.025% | 1.7% | 1153 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00071 | 281.1% | 0.1994% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00105 | 171.6% | -0.1797% | -1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00096 | 168.1% | 0.1606% | 1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00113 | 134.8% | 0.1527% | 1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00074 | 199.7% | 0.1479% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00056 | 230.9% | 0.1297% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 130.4% | 0.1197% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00090 | 121.7% | 0.1091% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00092 | 109.7% | 0.1010% | 0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00069 | 146.0% | -0.1003% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.31 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **66,467**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
