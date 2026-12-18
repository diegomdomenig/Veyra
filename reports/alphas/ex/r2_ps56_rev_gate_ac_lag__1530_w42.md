# r2_ps56_rev_gate_ac_lag__1530_w42

__1530 with rho_1 over the last 42 sessions.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.59** |
| Sharpe, gross, unsmoothed | 1.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.73 / 1.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.73 / 1.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 2.88 |
| IC t-stat (Newey-West, 10 lags) | 8.19 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 8.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -11.24 |
| Sharpe, net, traded one session later | -1.35 |
| Sharpe, net of the cost model ($100M) | -4.10 |
| annual return, net of 5 bps | -2.02% |
| daily turnover | 18.3% |
| cost-model cost a year | 6.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 0.27% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.59 | 1.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.59 | 1.40 |
| residual Sharpe after momentum and reversal | 1.73 | 1.48 |
| Sharpe, gross, returns clipped at ±30% | 1.73 | 1.51 |
| rank IC x 100 | 0.45 | 0.47 |
| IC t-stat | 8.19 | 7.84 |
| P&L t-stat, gross, unsmoothed | 5.23 | 4.80 |
| Sharpe, gross, best-net half-life | 0.35 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.31 | -1.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.59 | **1.73** | -0.00 | -0.05 | 0.02 |
| unsmoothed (h0) | 1.59 | 1.73 | -0.00 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.01 | 0.02 | 0.05 | -0.04 | 0.01 | -0.11 | 0.02 | 0.00 | -0.11 | -0.04 | 0.01 | -0.04 | -0.02 | 0.04 | 0.05 | -1.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.24 | 1.59 | -14.16% | 15.92% | 126.3% |
| 2 | -6.85 | 1.10 | -9.02% | 10.22% | 81.1% |
| 5 | -4.86 | 0.71 | -6.33% | 7.00% | 55.6% |
| 10 | -3.50 | 0.52 | -4.66% | 5.09% | 40.4% |
| 20 | -2.43 | 0.41 | -3.37% | 3.68% | 29.2% |
| 40 | -1.63 | 0.39 | -2.39% | 2.71% | 21.5% |
| 60 | -1.31 | 0.35 | -2.02% | 2.31% | 18.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.03 | -0.08 | -0.00 | -0.04 | -0.03 | -0.00 | -0.05 | 0.01 | -0.03 | 0.02 | -0.00 | -0.07 | -0.06 | -0.02 | -0.04 | -0.02 | 0.01 | -0.01 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | -0.40 | -18.44 | -0.40 | -18.44 | 2.18 | -0.08 |
| 2013 | 0.69 | 3.43 | -16.19 | 3.43 | -16.19 | 1.10 | -1.12 |
| 2014 | 0.34 | 0.58 | -16.27 | 0.58 | -16.27 | -1.26 | -3.08 |
| 2015 | 0.38 | 1.46 | -14.52 | 1.46 | -14.52 | 0.91 | -0.90 |
| 2016 | 0.47 | 2.60 | -11.32 | 2.60 | -11.32 | 0.40 | -1.35 |
| 2017 | 0.52 | 1.13 | -15.87 | 1.13 | -15.87 | 1.60 | -0.70 |
| 2018 | 0.45 | 2.05 | -15.02 | 2.05 | -15.02 | 1.60 | -0.53 |
| 2019 | 0.69 | 3.69 | -11.98 | 3.69 | -11.98 | 0.09 | -1.30 |
| 2020 | 0.68 | 2.16 | -4.18 | 2.16 | -4.18 | -0.07 | -1.25 |
| 2021 | 0.16 | 0.14 | -12.52 | 0.14 | -12.52 | -1.01 | -2.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.59

- Top 1% of name-days: 3% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.73 (return a year 2.03% against 2.01%).
- Against the market: long side 0.81% a year (Sharpe 1.14), short side 1.20% (Sharpe 1.64; positive = its names lagged the market); long share 40%. Raw: long 8.69%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 1.62% | 2.11 | 0.33 |
| mid | 11% | 0.23% | 0.31 | 0.34 |
| high | 8% | 0.16% | 0.26 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | 0.036% | 1.8% | 1383 |
| GLNG@2004-01-02 | GLNG | 0.033% | 1.6% | 2517 |
| CPE@2004-01-02 | CPE | -0.031% | -1.6% | 1426 |
| RVNC@2014-02-06 | RVNC | 0.030% | 1.5% | 1510 |
| WATT@2014-03-28 | WATT | 0.029% | 1.5% | 669 |
| CJES@2011-07-29 | CJES | 0.028% | 1.4% | 818 |
| YEXT@2017-04-13 | YEXT | 0.027% | 1.3% | 882 |
| EXAS@2004-01-02 | EXAS | -0.026% | -1.3% | 2516 |
| DVAX@2004-02-19 | DVAX | 0.026% | 1.3% | 1029 |
| SSYS@2004-01-02 | SSYS | -0.026% | -1.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00110 | 171.6% | -0.1893% | -0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00140 | 134.8% | 0.1883% | 0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00078 | 199.7% | -0.1553% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00092 | 168.1% | 0.1541% | 0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00079 | 151.2% | -0.1191% | -0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00048 | 230.9% | 0.1112% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00101 | 109.7% | 0.1107% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00109 | 95.2% | 0.1039% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00078 | 130.4% | 0.1018% | 0.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00036 | 281.1% | -0.1016% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.79 | 0.34 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **67,979**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
