# r2_ps55_rev_gate_illiq_shock__1530_gate_iprev

Z_3 ending at 15:30 times the close-panel gate I (bars to t-1 only): which input carries the 15:30 gain.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.26** |
| Sharpe, gross, unsmoothed | 2.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.27 / 2.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.31 / 2.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 3.04 |
| IC t-stat (Newey-West, 10 lags) | 9.55 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 9.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 7.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.44 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -1.94 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 12.4% |
| cost-model cost a year | 4.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.67% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.26 | 2.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.26 | 2.17 |
| residual Sharpe after momentum and reversal | 2.27 | 2.22 |
| Sharpe, gross, returns clipped at ±30% | 2.31 | 2.20 |
| rank IC x 100 | 0.45 | 0.46 |
| IC t-stat | 9.55 | 8.90 |
| P&L t-stat, gross, unsmoothed | 7.43 | 7.08 |
| Sharpe, gross, best-net half-life | 0.96 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.26 | **2.27** | -0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 2.26 | 2.27 | -0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.07 | 0.12 | -0.05 | -0.00 | 0.01 | 0.19 | 0.10 | -0.00 | 0.13 | -0.05 | -0.05 | -0.05 | -0.03 | 0.04 | 0.08 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.44 | 2.26 | -9.03% | 11.20% | 88.9% |
| 2 | -4.13 | 1.88 | -4.76% | 6.68% | 53.0% |
| 5 | -2.61 | 1.47 | -3.10% | 4.59% | 36.5% |
| 10 | -1.73 | 1.19 | -2.13% | 3.36% | 26.7% |
| 20 | -1.00 | 1.05 | -1.32% | 2.45% | 19.5% |
| 40 | -0.43 | 1.00 | -0.62% | 1.82% | 14.4% |
| 60 | -0.19 | 0.96 | -0.29% | 1.56% | 12.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.19 | 0.10 | 0.03 | -0.02 | 0.01 | 0.03 | -0.01 | -0.04 | -0.09 | 0.00 | -0.00 | -0.06 | -0.06 | -0.01 | 0.05 | 0.02 | 0.01 | 0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 2.55 | -10.66 | 2.55 | -10.66 | 0.85 | -0.05 |
| 2013 | 0.64 | 3.51 | -10.55 | 3.51 | -10.55 | 0.31 | -1.34 |
| 2014 | 0.50 | 3.46 | -10.70 | 3.46 | -10.70 | 1.56 | 0.62 |
| 2015 | 0.29 | 1.16 | -10.35 | 1.16 | -10.35 | -0.33 | -1.67 |
| 2016 | 0.48 | 2.33 | -7.67 | 2.33 | -7.67 | 2.93 | 1.53 |
| 2017 | 0.41 | 3.19 | -10.46 | 3.19 | -10.46 | 0.83 | -0.67 |
| 2018 | 0.28 | 2.68 | -10.09 | 2.68 | -10.09 | 2.37 | 0.92 |
| 2019 | 0.48 | 2.23 | -9.35 | 2.23 | -9.35 | -0.05 | -1.33 |
| 2020 | 0.61 | 2.32 | -4.59 | 2.32 | -4.59 | 0.31 | -0.70 |
| 2021 | 0.25 | 1.01 | -7.48 | 1.01 | -7.48 | 1.22 | 0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.26

- Top 1% of name-days: 32% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 2.31 (return a year 2.38% against 2.42%).
- Against the market: long side 1.09% a year (Sharpe 1.63), short side 1.33% (Sharpe 2.13; positive = its names lagged the market); long share 45%. Raw: long 8.97%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 1.32% | 1.87 | 0.33 |
| mid | 26% | 0.64% | 0.97 | 0.34 |
| high | 19% | 0.46% | 0.74 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.043% | 1.8% | 2009 |
| SNTA@2007-02-06 | MDGL | 0.036% | 1.5% | 1319 |
| UNT@2004-01-02 | UNT | -0.033% | -1.4% | 1929 |
| NVAX@2004-01-02 | NVAX | -0.030% | -1.2% | 980 |
| OLG@2004-01-02 | BRS | -0.029% | -1.2% | 1742 |
| ITCI@2014-01-31 | ITCI | -0.027% | -1.1% | 1595 |
| OSTK@2004-01-02 | OSTK | 0.027% | 1.1% | 2180 |
| CVEw@2009-11-17 | CVE | 0.026% | 1.1% | 2307 |
| WLL@2004-01-02 | WLL | 0.024% | 1.0% | 2077 |
| ZONA@2004-01-02 | RPRX | 0.024% | 1.0% | 674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00096 | 281.1% | 0.2709% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00098 | 193.5% | -0.1893% | -0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00120 | 124.5% | 0.1498% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1366% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00091 | 130.4% | -0.1188% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00086 | 119.6% | 0.1033% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00103 | 99.8% | -0.1031% | -0.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00103 | 98.0% | -0.1006% | -0.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00106 | 92.6% | -0.0983% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00095 | 95.1% | -0.0904% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.72 | 0.42 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **59,656**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
