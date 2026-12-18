# r2_ea71_runup_reversal_into_release__off_ctrl

EA71 CONTROL: minus the industry-relative move over t-3 .. t-1 over its 63-session std, on every name outside the expected windows W(2) of the next release and with no release known in t-4 .. t (plain off-event reversal at the same scaling); ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.07** |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.09 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.44 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.62 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.98 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 21.2% |
| cost-model cost a year | 6.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.76% / 1.40% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.07 | 0.84 |
| residual Sharpe after momentum and reversal | 0.77 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.86 |
| rank IC x 100 | 0.23 | 0.39 |
| IC t-stat | 1.44 | 1.89 |
| P&L t-stat, gross, unsmoothed | 2.62 | 2.41 |
| Sharpe, gross, best-net half-life | 0.85 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.04 |
| best-net half-life | 10 | 20 |
| style R² | 0.60 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.07 | **0.77** | 0.00 | 0.77 | 0.72 |
| unsmoothed (h0) | 1.07 | 0.77 | 0.00 | 0.77 | 0.72 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.35 | 0.02 | -0.10 | 0.07 | 0.24 | -0.28 | -0.64 | -0.08 | -0.27 | 0.15 | 0.28 | 0.20 | 0.19 | -0.03 | 0.60 | -1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.98 | 1.07 | -6.70% | 10.06% | 79.9% |
| 2 | -0.66 | 1.02 | -2.40% | 5.86% | 46.5% |
| 5 | -0.20 | 0.90 | -0.72% | 3.76% | 29.8% |
| 10 | 0.06 | 0.85 | 0.22% | 2.67% | 21.2% |
| 20 | 0.05 | 0.63 | 0.20% | 1.98% | 15.7% |
| 40 | -0.05 | 0.37 | -0.20% | 1.49% | 11.8% |
| 60 | -0.13 | 0.23 | -0.55% | 1.29% | 10.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.13 | -0.00 | -0.12 | -0.01 | 0.10 | -0.12 | -0.18 | -0.15 | 0.10 | 0.25 | 0.10 | -0.04 | -0.05 | 0.02 | 0.08 | 0.04 | 0.06 | -0.14 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.88 | 4.24 | -2.01 | 4.24 | -2.01 | 2.17 | 0.74 |
| 2013 | 0.34 | 2.00 | -5.63 | 2.00 | -5.63 | 0.83 | -0.83 |
| 2014 | 0.10 | -0.00 | -4.73 | -0.00 | -4.73 | -0.27 | -1.23 |
| 2015 | 0.52 | 1.57 | -2.82 | 1.57 | -2.82 | -0.38 | -1.24 |
| 2016 | -0.47 | -0.17 | -4.54 | -0.17 | -4.54 | 1.09 | -0.05 |
| 2017 | 0.32 | 1.34 | -4.18 | 1.34 | -4.18 | 1.28 | 0.00 |
| 2018 | 0.24 | 1.23 | -3.99 | 1.23 | -3.99 | 0.18 | -1.01 |
| 2019 | -0.58 | -0.60 | -5.34 | -0.60 | -5.34 | 2.28 | 1.09 |
| 2020 | 0.96 | 2.32 | 0.99 | 2.32 | 0.99 | 1.17 | 0.82 |
| 2021 | -0.05 | 0.32 | -2.09 | 0.32 | -2.09 | 1.45 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.07

- Top 1% of name-days: 50% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 3.57% against 3.62%).
- Against the market: long side 1.71% a year (Sharpe 0.93), short side 1.92% (Sharpe 1.09; positive = its names lagged the market); long share 47%. Raw: long 9.59%, short -5.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.17% | 0.90 | 0.34 |
| mid | 35% | 1.27% | 0.89 | 0.34 |
| high | 32% | 1.17% | 0.85 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WTW@2004-01-02 | WW | -0.031% | -0.9% | 2322 |
| AVII@2004-01-02 | SRPT | -0.031% | -0.9% | 2021 |
| MXWL@2004-01-02 | MXWL | -0.030% | -0.8% | 811 |
| BAS@2005-12-09 | BAS | 0.030% | 0.8% | 1383 |
| GME@2004-01-02 | GME | -0.030% | -0.8% | 1969 |
| XON@2013-08-08 |  | 0.029% | 0.8% | 1343 |
| OSTK@2004-01-02 | OSTK | -0.028% | -0.8% | 1861 |
| ESPR@2013-06-26 | ESPR | -0.027% | -0.8% | 1543 |
| AMG@2004-01-02 | AMG | 0.027% | 0.7% | 2203 |
| SIG@2004-11-16 | SIG | 0.027% | 0.7% | 2198 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00123 | 295.4% | 0.3625% | 1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00066 | 281.1% | -0.1866% | -0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00165 | 110.5% | 0.1828% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00091 | 193.5% | 0.1753% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00105 | 145.0% | 0.1526% | 0.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00083 | 172.2% | 0.1423% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00081 | 171.6% | 0.1383% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00099 | 130.4% | 0.1295% | 0.4% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00176 | 69.6% | -0.1225% | -0.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00099 | 121.7% | 0.1207% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.26 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **68,896**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
