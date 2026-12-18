# r2_ps56_rev_gate_ac_lag__1530_w21_r12

z at 15:30 times clip(mean(rho_1, rho_2))/0.3, 21 sessions.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.89** |
| Sharpe, gross, unsmoothed | 1.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.89 / 1.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.03 / 2.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 6% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 2.99 |
| IC t-stat (Newey-West, 10 lags) | 7.83 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 7.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.88 |
| Sharpe, net, traded one session later | -1.04 |
| Sharpe, net of the cost model ($100M) | -3.24 |
| annual return, net of 5 bps | -1.60% |
| daily turnover | 18.4% |
| cost-model cost a year | 6.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 0.41% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.89 | 1.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.89 | 1.27 |
| residual Sharpe after momentum and reversal | 1.89 | 1.26 |
| Sharpe, gross, returns clipped at ±30% | 2.03 | 1.37 |
| rank IC x 100 | 0.60 | 0.59 |
| IC t-stat | 7.83 | 6.61 |
| P&L t-stat, gross, unsmoothed | 5.17 | 3.85 |
| Sharpe, gross, best-net half-life | 0.52 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 | -0.79 |
| best-net half-life | 60 | 60 |
| style R² | 0.36 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.89 | **1.89** | -0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 1.89 | 1.89 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.21 | -0.03 | -0.05 | 0.04 | 0.12 | -0.48 | -0.23 | -0.21 | -0.27 | 0.20 | 0.24 | 0.14 | 0.15 | -0.14 | 0.36 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.88 | 1.89 | -13.72% | 16.09% | 127.7% |
| 2 | -4.98 | 1.65 | -7.81% | 10.15% | 80.6% |
| 5 | -3.24 | 1.27 | -5.17% | 6.94% | 55.1% |
| 10 | -2.22 | 1.07 | -3.58% | 5.06% | 40.2% |
| 20 | -1.52 | 0.84 | -2.53% | 3.67% | 29.2% |
| 40 | -1.03 | 0.64 | -1.83% | 2.71% | 21.5% |
| 60 | -0.86 | 0.52 | -1.60% | 2.31% | 18.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.07 | 0.03 | -0.02 | -0.05 | -0.10 | -0.07 | 0.01 | -0.03 | -0.09 | 0.04 | 0.01 | 0.01 | -0.03 | 0.01 | -0.10 | 0.01 | -0.01 | 0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | -0.08 | -17.88 | -0.08 | -17.88 | 1.62 | -0.20 |
| 2013 | 0.71 | 3.13 | -15.00 | 3.13 | -15.00 | 2.26 | -0.09 |
| 2014 | 0.57 | 1.29 | -12.90 | 1.29 | -12.90 | -0.90 | -2.40 |
| 2015 | 0.78 | 2.43 | -10.65 | 2.43 | -10.65 | 0.15 | -1.31 |
| 2016 | 0.90 | 2.73 | -8.82 | 2.73 | -8.82 | 2.42 | 0.66 |
| 2017 | 0.58 | 1.24 | -14.53 | 1.24 | -14.53 | -0.05 | -1.88 |
| 2018 | 0.44 | 2.28 | -11.48 | 2.28 | -11.48 | 0.86 | -0.70 |
| 2019 | 0.81 | 2.77 | -11.80 | 2.77 | -11.80 | -0.02 | -1.17 |
| 2020 | 0.63 | 1.86 | -4.46 | 1.86 | -4.46 | 0.56 | -0.35 |
| 2021 | 0.37 | 2.05 | -8.80 | 2.05 | -8.80 | -0.14 | -1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.89

- Top 1% of name-days: 6% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 2.03 (return a year 2.72% against 2.62%).
- Against the market: long side 1.01% a year (Sharpe 1.29), short side 1.61% (Sharpe 2.08; positive = its names lagged the market); long share 39%. Raw: long 8.90%, short -6.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 1.69% | 2.11 | 0.33 |
| mid | 24% | 0.63% | 0.84 | 0.34 |
| high | 12% | 0.31% | 0.49 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.037% | -1.4% | 2013 |
| WPXw@2011-12-12 |  | 0.029% | 1.1% | 1953 |
| GLNG@2004-01-02 | GLNG | 0.029% | 1.1% | 2517 |
| SCHN@2004-01-02 | SCHN | 0.028% | 1.1% | 2517 |
| METH@2004-01-09 | MEI | 0.026% | 1.0% | 2055 |
| PTCT@2013-06-20 | PTCT | -0.025% | -1.0% | 1825 |
| KRYS@2017-09-20 | KRYS | 0.025% | 0.9% | 588 |
| RDC@2004-01-02 |  | -0.025% | -0.9% | 1830 |
| TSRO@2012-06-28 |  | -0.025% | -0.9% | 1399 |
| YEXT@2017-04-13 | YEXT | 0.024% | 0.9% | 882 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00107 | 171.6% | -0.1831% | -0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00161 | 95.2% | 0.1534% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00095 | 146.0% | -0.1383% | -0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00089 | 151.2% | -0.1342% | -0.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00048 | 281.1% | -0.1337% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00093 | 134.8% | 0.1251% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00068 | 168.1% | -0.1146% | -0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00057 | 199.7% | -0.1139% | -0.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00168 | 67.9% | -0.1139% | -0.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00128 | 85.8% | 0.1097% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.01 | 0.45 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **68,077**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
