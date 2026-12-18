# r2_ps56_rev_gate_ac_lag__1530_w63

__1530 with a 63-session window for rho_1.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.44** |
| Sharpe, gross, unsmoothed | 1.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.59 / 1.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.51 / 1.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 11% / 10% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 2.55 |
| IC t-stat (Newey-West, 10 lags) | 7.63 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 7.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -11.28 |
| Sharpe, net, traded one session later | -1.46 |
| Sharpe, net of the cost model ($100M) | -3.90 |
| annual return, net of 5 bps | -1.86% |
| daily turnover | 18.3% |
| cost-model cost a year | 6.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.44 | 1.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.44 | 1.26 |
| residual Sharpe after momentum and reversal | 1.59 | 1.36 |
| Sharpe, gross, returns clipped at ±30% | 1.51 | 1.31 |
| rank IC x 100 | 0.39 | 0.40 |
| IC t-stat | 7.63 | 7.14 |
| P&L t-stat, gross, unsmoothed | 5.10 | 4.66 |
| Sharpe, gross, best-net half-life | 0.44 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.17 | -1.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.44 | **1.59** | 0.01 | -0.06 | 0.03 |
| unsmoothed (h0) | 1.44 | 1.59 | 0.01 | -0.06 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.00 | 0.03 | 0.03 | -0.01 | 0.00 | -0.03 | 0.02 | 0.04 | -0.07 | -0.04 | -0.02 | -0.06 | -0.04 | 0.05 | 0.02 | -1.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.28 | 1.44 | -14.28% | 15.86% | 125.8% |
| 2 | -7.03 | 0.84 | -9.37% | 10.24% | 81.2% |
| 5 | -5.12 | 0.45 | -6.68% | 7.02% | 55.8% |
| 10 | -3.69 | 0.34 | -4.91% | 5.11% | 40.5% |
| 20 | -2.50 | 0.34 | -3.48% | 3.69% | 29.3% |
| 40 | -1.55 | 0.43 | -2.32% | 2.72% | 21.6% |
| 60 | -1.17 | 0.44 | -1.86% | 2.31% | 18.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | -0.02 | -0.10 | -0.02 | -0.04 | -0.02 | 0.04 | -0.06 | -0.01 | -0.05 | 0.03 | 0.01 | 0.01 | -0.04 | -0.02 | -0.04 | 0.00 | -0.00 | -0.02 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | -0.20 | -17.75 | -0.20 | -17.75 | 3.01 | 0.92 |
| 2013 | 0.57 | 3.10 | -17.31 | 3.10 | -17.31 | 0.99 | -1.22 |
| 2014 | 0.38 | 1.17 | -15.33 | 1.17 | -15.33 | 0.77 | -0.59 |
| 2015 | 0.38 | 1.72 | -14.67 | 1.72 | -14.67 | 0.90 | -0.99 |
| 2016 | 0.43 | 2.13 | -12.00 | 2.13 | -12.00 | 0.33 | -1.32 |
| 2017 | 0.37 | 0.62 | -17.03 | 0.62 | -17.03 | 0.21 | -2.13 |
| 2018 | 0.38 | 1.54 | -14.77 | 1.54 | -14.77 | 0.90 | -1.13 |
| 2019 | 0.59 | 2.81 | -13.47 | 2.81 | -13.47 | -0.43 | -1.75 |
| 2020 | 0.43 | 1.50 | -4.54 | 1.50 | -4.54 | -0.00 | -1.22 |
| 2021 | 0.20 | 1.57 | -12.03 | 1.57 | -12.03 | -0.74 | -2.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.44

- Top 1% of name-days: 18% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.51 (return a year 1.76% against 1.83%).
- Against the market: long side 0.67% a year (Sharpe 0.96), short side 1.16% (Sharpe 1.54; positive = its names lagged the market); long share 36%. Raw: long 8.55%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 1.32% | 1.75 | 0.33 |
| mid | 13% | 0.25% | 0.34 | 0.34 |
| high | 14% | 0.26% | 0.43 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.034% | 1.9% | 2327 |
| CD@2004-01-02 | CAR | 0.033% | 1.8% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.031% | 1.7% | 2517 |
| WATT@2014-03-28 | WATT | 0.029% | 1.6% | 669 |
| LL@2007-11-09 | LL | -0.027% | -1.5% | 2075 |
| NLNK@2011-11-11 | NLNK | 0.026% | 1.4% | 1049 |
| ALGN@2004-01-02 | ALGN | 0.025% | 1.4% | 2517 |
| VDSI@2004-01-02 | OSPN | 0.025% | 1.3% | 1803 |
| ARNA@2004-01-02 | ARNA | 0.024% | 1.3% | 1614 |
| W@2014-10-02 | W | -0.024% | -1.3% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00076 | 281.1% | 0.2137% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00111 | 171.6% | -0.1908% | -1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00126 | 134.8% | 0.1702% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00101 | 168.1% | 0.1691% | 0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00084 | 199.7% | 0.1673% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00070 | 230.9% | 0.1615% | 0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00080 | 151.2% | -0.1204% | -0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00123 | 95.2% | 0.1175% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00104 | 109.7% | 0.1145% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 130.4% | 0.1137% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.71 | 0.25 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **66,957**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
