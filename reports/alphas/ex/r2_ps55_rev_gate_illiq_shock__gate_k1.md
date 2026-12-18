# r2_ps55_rev_gate_illiq_shock__gate_k1

The gate term alone with k = 1.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.82 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 11% / 12% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.26 |
| IC t-stat (Newey-West, 10 lags) | 3.93 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 3.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 |
| Sharpe, net of 5 bps/side, best-gross half-life | -14.57 |
| Sharpe, net, traded one session later | -1.12 |
| Sharpe, net of the cost model ($100M) | -3.76 |
| annual return, net of 5 bps | -1.59% |
| daily turnover | 18.2% |
| cost-model cost a year | 6.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.49% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.73 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.83 | 0.62 |
| residual Sharpe after momentum and reversal | 0.82 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.59 |
| rank IC x 100 | 0.19 | 0.17 |
| IC t-stat | 3.93 | 3.09 |
| P&L t-stat, gross, unsmoothed | 2.52 | 1.84 |
| Sharpe, gross, best-net half-life | 0.60 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 | -0.92 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.83 | **0.82** | 0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.83 | 0.82 | 0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.07 | 0.11 | -0.05 | 0.01 | -0.01 | 0.26 | 0.11 | 0.04 | 0.12 | -0.06 | -0.08 | -0.09 | -0.06 | 0.05 | 0.10 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -14.57 | 0.83 | -15.44% | 16.06% | 127.5% |
| 2 | -8.08 | 0.83 | -9.33% | 10.03% | 79.6% |
| 5 | -5.32 | 0.71 | -6.25% | 6.84% | 54.3% |
| 10 | -3.64 | 0.62 | -4.47% | 4.98% | 39.5% |
| 20 | -2.34 | 0.59 | -3.09% | 3.62% | 28.7% |
| 40 | -1.39 | 0.60 | -2.04% | 2.69% | 21.3% |
| 60 | -0.98 | 0.60 | -1.59% | 2.30% | 18.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.04 | 0.04 | 0.03 | -0.09 | 0.01 | -0.02 | 0.00 | -0.05 | -0.03 | -0.02 | 0.00 | -0.06 | -0.06 | -0.01 | 0.00 | 0.04 | 0.04 | 0.03 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 0.54 | -18.07 | 0.54 | -18.07 | 1.02 | -0.05 |
| 2013 | 0.62 | 3.00 | -16.14 | 3.00 | -16.14 | -0.09 | -2.43 |
| 2014 | 0.25 | 1.83 | -17.62 | 1.83 | -17.62 | 1.80 | 0.43 |
| 2015 | -0.11 | -1.19 | -16.66 | -1.19 | -16.66 | -0.04 | -2.08 |
| 2016 | 0.44 | 1.51 | -12.58 | 1.51 | -12.58 | 2.51 | 0.60 |
| 2017 | 0.14 | 1.35 | -17.93 | 1.35 | -17.93 | -0.66 | -2.71 |
| 2018 | 0.18 | 2.39 | -14.53 | 2.39 | -14.53 | 0.72 | -1.22 |
| 2019 | 0.21 | 1.21 | -15.50 | 1.21 | -15.50 | -0.37 | -2.18 |
| 2020 | -0.00 | -0.09 | -10.42 | -0.09 | -10.42 | 0.01 | -1.44 |
| 2021 | -0.05 | -0.66 | -14.25 | -0.66 | -14.25 | 0.55 | -0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.83

- Top 1% of name-days: 25% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 0.78% against 0.87%).
- Against the market: long side 0.42% a year (Sharpe 0.64), short side 0.46% (Sharpe 0.75; positive = its names lagged the market); long share 48%. Raw: long 8.30%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.25% | 0.36 | 0.34 |
| mid | 68% | 0.59% | 0.87 | 0.33 |
| high | 4% | 0.03% | 0.06 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.050% | 5.7% | 2323 |
| NVAX@2004-01-02 | NVAX | -0.044% | -5.1% | 980 |
| ITCI@2014-01-31 | ITCI | -0.044% | -5.0% | 1595 |
| ICPT@2012-10-11 | ICPT | 0.036% | 4.1% | 2009 |
| SNTA@2007-02-06 | MDGL | 0.032% | 3.6% | 1319 |
| OMER@2009-10-08 | OMER | -0.028% | -3.2% | 1742 |
| SAVE@2011-05-26 | SAVE | 0.027% | 3.1% | 2412 |
| AVAN@2008-04-07 | CLDX | 0.026% | 3.0% | 921 |
| WATT@2014-03-28 | WATT | 0.026% | 3.0% | 669 |
| IIVI@2004-01-02 | IIVI | 0.023% | 2.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00103 | 281.1% | 0.2893% | 3.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00099 | 193.5% | -0.1913% | -2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00113 | 168.1% | 0.1900% | 2.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00083 | 199.7% | 0.1657% | 1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00093 | 171.6% | 0.1601% | 1.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00109 | 124.5% | 0.1355% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00054 | 230.9% | 0.1244% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00075 | 145.0% | 0.1086% | 1.2% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00104 | 92.6% | 0.0959% | 1.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00109 | -87.3% | 0.0955% | 1.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.28 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **56,604**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
