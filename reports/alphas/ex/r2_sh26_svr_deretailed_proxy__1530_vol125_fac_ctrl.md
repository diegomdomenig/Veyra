# r2_sh26_svr_deretailed_proxy__1530_vol125_fac_ctrl

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; Control: -Z_63(fac) of d, fac the removed (fitted) part of the regression without return terms, on names with today's volume at least 1.25 times normal, 0 elsewhere; z transform (with q*'s sign: is facilitation bullish?).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 200% / 22% / 31% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.47 |
| IC t-stat (Newey-West, 10 lags) | -1.51 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 71% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.59 |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -1.53 |
| annual return, net of 5 bps | -1.06% |
| daily turnover | 8.8% |
| cost-model cost a year | 3.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / -0.29% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.79 |
| residual Sharpe after momentum and reversal | 0.67 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.67 |
| rank IC x 100 | -0.16 | -0.05 |
| IC t-stat | -1.51 | -0.51 |
| P&L t-stat, gross, unsmoothed | 2.31 | 2.63 |
| Sharpe, gross, best-net half-life | 0.15 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.74 | **0.67** | -0.02 | 0.06 | 0.01 |
| unsmoothed (h0) | 0.74 | 0.67 | -0.02 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.10 | -0.26 | 0.03 | -0.05 | 0.01 | -0.42 | -0.01 | -0.23 | 0.27 | 0.20 | 0.19 | 0.24 | 0.21 | -0.19 | 0.31 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.59 | 0.74 | -15.39% | 16.63% | 132.0% |
| 2 | -3.17 | 0.52 | -5.84% | 6.55% | 51.9% |
| 5 | -1.92 | 0.26 | -3.49% | 3.71% | 29.5% |
| 10 | -1.36 | 0.14 | -2.47% | 2.47% | 19.6% |
| 20 | -0.94 | 0.13 | -1.74% | 1.73% | 13.7% |
| 40 | -0.64 | 0.16 | -1.23% | 1.29% | 10.2% |
| 60 | -0.54 | 0.15 | -1.06% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.14 | -0.20 | -0.13 | -0.30 | -0.07 | -0.11 | -0.06 | -0.10 | -0.16 | -0.09 | 0.06 | -0.03 | -0.00 | -0.06 | -0.00 | -0.01 | 0.05 | 0.09 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.66 | -10.54 | 0.66 | -10.54 | 1.54 | 0.50 |
| 2013 | -0.21 | 1.16 | -10.46 | 1.16 | -10.46 | 1.01 | -0.04 |
| 2014 | -0.16 | 1.75 | -8.32 | 1.75 | -8.32 | -0.07 | -1.06 |
| 2015 | -0.24 | 1.28 | -6.82 | 1.28 | -6.82 | 0.02 | -0.82 |
| 2016 | -0.06 | 2.51 | -5.98 | 2.51 | -5.98 | 0.86 | -0.04 |
| 2017 | -0.19 | -1.09 | -10.50 | -1.09 | -10.50 | -0.59 | -1.50 |
| 2018 | -0.54 | 1.28 | -7.55 | 1.28 | -7.55 | 1.53 | 0.57 |
| 2019 | 0.17 | 0.43 | -7.35 | 0.43 | -7.35 | -0.74 | -1.60 |
| 2020 | -0.41 | 0.35 | -4.92 | 0.35 | -4.92 | -1.23 | -1.59 |
| 2021 | 0.05 | -0.42 | -8.97 | -0.42 | -8.97 | 1.21 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.74

- Top 1% of name-days: 200% of the gross P&L (22% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.15% against 1.49%).
- Against the market: long side 2.09% a year (Sharpe 1.12), short side -0.59% (Sharpe -0.46; positive = its names lagged the market); long share 140%. Raw: long 9.97%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.46% | 0.35 | 0.34 |
| mid | 70% | 1.04% | 0.77 | 0.34 |
| high | -0% | -0.01% | -0.01 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 |  | 0.126% | 8.5% | 898 |
| AVII@2004-01-02 | SRPT | 0.084% | 5.6% | 2294 |
| MGNX@2013-10-10 | MGNX | 0.079% | 5.3% | 1709 |
| MSTR@2004-01-02 | MSTR | 0.066% | 4.4% | 2478 |
| ARCT@2017-11-16 | ARCT | -0.064% | -4.3% | 324 |
| CIR@2004-01-02 | CIR | 0.058% | 3.9% | 2342 |
| AXK@2004-01-02 | AXDX | 0.057% | 3.8% | 1269 |
| INFN@2007-06-07 | INFN | 0.053% | 3.6% | 1822 |
| FSLR@2006-11-17 | FSLR | -0.053% | -3.6% | 2517 |
| ATRA@2014-10-16 | ATRA | 0.053% | 3.5% | 1541 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00557 | 171.6% | 0.9558% | 6.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00377 | 130.4% | 0.4912% | 3.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00352 | 134.8% | -0.4752% | -3.2% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00398 | 92.4% | 0.3681% | 2.5% |  |
| 2020-11-30 | APPN@2017-05-25 | APPN | 0.01185 | -27.8% | -0.3294% | -2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00170 | 193.5% | 0.3291% | 2.2% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00445 | 72.0% | 0.3203% | 2.2% |  |
| 2017-11-27 | SQ@2015-11-19 | SQ | 0.01954 | -16.0% | -0.3135% | -2.1% |  |
| 2020-11-30 | MSTR@2004-01-02 | MSTR | 0.01183 | 26.4% | 0.3118% | 2.1% |  |
| 2018-11-26 | OSTK@2004-01-02 | OSTK | -0.01913 | -16.1% | 0.3081% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.17 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **66,131**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
