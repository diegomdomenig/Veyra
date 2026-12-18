# r2_ps31_ats_signed_move__1530_perp

__1530_reg with tsz net of the 09:30-15:30 dollar-volume shock (cross-sectional OLS each day): trade size, not volume.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.28** |
| Sharpe, gross, unsmoothed | 1.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.26 / 1.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 12% / 10% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.84 |
| IC t-stat (Newey-West, 10 lags) | 5.36 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 5.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.92 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.77 |
| Sharpe, net, traded one session later | -1.02 |
| Sharpe, net of the cost model ($100M) | -2.56 |
| annual return, net of 5 bps | -1.53% |
| daily turnover | 11.8% |
| cost-model cost a year | 4.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / -0.15% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.28 | 1.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.28 | 1.08 |
| residual Sharpe after momentum and reversal | 1.08 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 1.06 |
| rank IC x 100 | 0.29 | 0.26 |
| IC t-stat | 5.36 | 4.46 |
| P&L t-stat, gross, unsmoothed | 3.68 | 3.25 |
| Sharpe, gross, best-net half-life | 0.13 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.92 | -0.64 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.28 | **1.08** | 0.01 | 0.09 | 0.08 |
| unsmoothed (h0) | 1.28 | 1.08 | 0.01 | 0.09 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.17 | 0.25 | 0.01 | -0.08 | 0.30 | 0.03 | -0.33 | 0.15 | -0.06 | -0.09 | 0.02 | -0.08 | -0.03 | 0.19 | 0.25 | -1.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.77 | 1.28 | -9.40% | 10.69% | 84.9% |
| 2 | -4.01 | 0.99 | -5.19% | 6.22% | 49.3% |
| 5 | -2.57 | 0.80 | -3.49% | 4.33% | 34.4% |
| 10 | -1.77 | 0.67 | -2.49% | 3.19% | 25.3% |
| 20 | -1.28 | 0.46 | -1.90% | 2.34% | 18.6% |
| 40 | -1.03 | 0.23 | -1.63% | 1.74% | 13.8% |
| 60 | -0.92 | 0.13 | -1.53% | 1.49% | 11.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.04 | 0.02 | 0.07 | 0.02 | 0.05 | 0.03 | 0.02 | 0.01 | -0.01 | -0.02 | 0.04 | 0.09 | 0.00 | -0.01 | -0.04 | 0.02 | 0.11 | 0.13 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 1.31 | -10.89 | 1.31 | -10.89 | -0.84 | -2.33 |
| 2013 | 0.43 | 0.99 | -10.23 | 0.99 | -10.23 | -0.07 | -1.63 |
| 2014 | 0.39 | 0.50 | -8.58 | 0.50 | -8.58 | -1.53 | -2.42 |
| 2015 | 0.02 | 0.06 | -9.29 | 0.06 | -9.29 | -0.49 | -1.43 |
| 2016 | 0.03 | 1.23 | -7.95 | 1.23 | -7.95 | 1.09 | -0.22 |
| 2017 | 0.48 | 3.06 | -8.86 | 3.06 | -8.86 | 0.04 | -1.48 |
| 2018 | 0.71 | 4.82 | -5.53 | 4.82 | -5.53 | 0.21 | -1.14 |
| 2019 | 0.06 | -0.28 | -11.82 | -0.28 | -11.82 | 0.62 | -0.86 |
| 2020 | 0.24 | 0.79 | -4.96 | 0.79 | -4.96 | 1.62 | 0.87 |
| 2021 | 0.19 | 1.43 | -6.22 | 1.43 | -6.22 | 0.23 | -0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.28

- Top 1% of name-days: 30% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 1.43% against 1.55%).
- Against the market: long side 0.59% a year (Sharpe 0.73), short side 0.95% (Sharpe 1.37; positive = its names lagged the market); long share 38%. Raw: long 8.48%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 1.02% | 1.35 | 0.35 |
| mid | 39% | 0.61% | 0.83 | 0.34 |
| high | -5% | -0.08% | -0.11 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UIS@2004-01-02 | UIS | 0.033% | 2.2% | 2517 |
| UNT@2004-01-02 | UNT | -0.032% | -2.1% | 1929 |
| HIBB@2004-01-02 | HIBB | 0.029% | 1.9% | 2517 |
| XENT@2014-07-24 | XENT | 0.028% | 1.8% | 1580 |
| RGNX@2015-09-17 | RGNX | 0.028% | 1.8% | 1012 |
| NAV@2004-01-02 |  | 0.028% | 1.8% | 2390 |
| SRNE@2013-10-25 | SRNE | -0.026% | -1.7% | 777 |
| CPS@2013-10-17 | CPS | 0.025% | 1.6% | 1392 |
| BCRX@2004-01-02 | BCRX | 0.024% | 1.6% | 879 |
| WWW@2004-01-02 | WWW | 0.024% | 1.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00095 | 171.6% | -0.1632% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00084 | 193.5% | -0.1620% | -1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00110 | 146.0% | 0.1600% | 1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00093 | 151.2% | 0.1408% | 0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00043 | 295.4% | 0.1275% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 130.4% | 0.1199% | 0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00080 | 145.0% | 0.1165% | 0.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00115 | 99.8% | 0.1145% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00102 | 109.7% | 0.1113% | 0.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00117 | 92.6% | 0.1082% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.24 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **29,150**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
