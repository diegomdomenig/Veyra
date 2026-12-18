# r2_ps56_rev_gate_ac_lag__1530_perp

__1530 with rho_1 net of R(liquidity) and R(sigma) (OLS each day).

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.16** |
| Sharpe, gross, unsmoothed | 1.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.31 / 1.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.18 / 1.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 12% / 18% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 2.04 |
| IC t-stat (Newey-West, 10 lags) | 6.55 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 6.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 |
| Sharpe, net of 5 bps/side, best-gross half-life | -11.88 |
| Sharpe, net, traded one session later | -1.31 |
| Sharpe, net of the cost model ($100M) | -3.53 |
| annual return, net of 5 bps | -1.55% |
| daily turnover | 18.2% |
| cost-model cost a year | 6.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 1.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.16 | 1.08 |
| residual Sharpe after momentum and reversal | 1.31 | 1.19 |
| Sharpe, gross, returns clipped at ±30% | 1.18 | 1.11 |
| rank IC x 100 | 0.30 | 0.34 |
| IC t-stat | 6.55 | 6.57 |
| P&L t-stat, gross, unsmoothed | 4.23 | 4.17 |
| Sharpe, gross, best-net half-life | 0.58 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 | -0.83 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.16 | **1.31** | -0.00 | -0.05 | 0.02 |
| unsmoothed (h0) | 1.16 | 1.31 | -0.00 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.04 | -0.02 | 0.06 | -0.01 | -0.04 | -0.07 | 0.02 | 0.00 | -0.03 | -0.02 | 0.00 | -0.02 | -0.02 | 0.02 | 0.02 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.88 | 1.16 | -14.60% | 15.78% | 125.3% |
| 2 | -7.35 | 0.56 | -9.76% | 10.26% | 81.4% |
| 5 | -5.22 | 0.32 | -6.88% | 7.05% | 56.0% |
| 10 | -3.60 | 0.38 | -4.87% | 5.13% | 40.7% |
| 20 | -2.27 | 0.47 | -3.28% | 3.70% | 29.4% |
| 40 | -1.29 | 0.57 | -2.05% | 2.70% | 21.5% |
| 60 | -0.91 | 0.58 | -1.55% | 2.29% | 18.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | -0.03 | -0.06 | -0.05 | -0.05 | -0.08 | 0.06 | -0.05 | 0.06 | -0.06 | 0.02 | -0.06 | 0.05 | -0.01 | 0.05 | -0.00 | -0.02 | 0.01 | 0.01 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 0.89 | -17.35 | 0.89 | -17.35 | 2.07 | 1.02 |
| 2013 | 0.59 | 3.19 | -16.65 | 3.19 | -16.65 | 0.64 | -1.57 |
| 2014 | 0.14 | 1.48 | -16.15 | 1.48 | -16.15 | 1.53 | 0.07 |
| 2015 | 0.24 | 2.05 | -15.35 | 2.05 | -15.35 | 0.37 | -1.44 |
| 2016 | 0.24 | 0.89 | -13.48 | 0.89 | -13.48 | 0.48 | -1.26 |
| 2017 | 0.17 | 0.06 | -18.67 | 0.06 | -18.67 | 0.26 | -1.81 |
| 2018 | 0.26 | 1.54 | -14.74 | 1.54 | -14.74 | 1.14 | -0.82 |
| 2019 | 0.44 | 2.54 | -13.73 | 2.54 | -13.73 | -0.17 | -1.76 |
| 2020 | 0.32 | 0.48 | -5.69 | 0.48 | -5.69 | 0.87 | -0.31 |
| 2021 | 0.22 | 1.21 | -12.66 | 1.21 | -12.66 | -1.50 | -2.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.16

- Top 1% of name-days: 3% of the gross P&L (12% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 1.34% against 1.43%).
- Against the market: long side 0.45% a year (Sharpe 0.65), short side 0.98% (Sharpe 1.36; positive = its names lagged the market); long share 32%. Raw: long 8.34%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 1.10% | 1.48 | 0.33 |
| mid | 28% | 0.40% | 0.57 | 0.33 |
| high | -5% | -0.08% | -0.13 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NLNK@2011-11-11 | NLNK | 0.038% | 2.7% | 1048 |
| BAS@2005-12-09 | BAS | 0.038% | 2.6% | 1382 |
| PETD@2004-01-02 | PDCE | 0.034% | 2.4% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.034% | 2.4% | 1741 |
| AVII@2004-01-02 | SRPT | 0.030% | 2.1% | 2326 |
| WATT@2014-03-28 | WATT | 0.028% | 2.0% | 668 |
| SWIR@2004-01-02 | SWIR | -0.028% | -2.0% | 1869 |
| PENN@2004-01-02 | PENN | 0.027% | 1.9% | 2517 |
| NNBR@2004-02-06 | NNBR | 0.026% | 1.8% | 1152 |
| OVAS@2013-04-30 | OVAS | 0.025% | 1.8% | 462 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00071 | 281.1% | 0.1991% | 1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00106 | 171.6% | -0.1813% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00098 | 168.1% | 0.1641% | 1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00074 | 199.7% | 0.1475% | 1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 130.4% | 0.1196% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00051 | 230.9% | 0.1188% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00088 | 121.7% | 0.1071% | 0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00076 | 134.8% | 0.1026% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00090 | 109.7% | 0.0988% | 0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00091 | 108.0% | 0.0982% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.32 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **67,167**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
