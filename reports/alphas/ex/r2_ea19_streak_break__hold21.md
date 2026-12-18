# r2_ea19_streak_break__hold21

EA19: the first miss after a run of K >= 4 consensus EPS beats scores -min(K, 8)/8, the first beat after K >= 3 misses +min(K, 8)/8 (K counts at most 16 earlier releases), from the release's known session, against 0 for the rest of the universe; held 21 sessions.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.04** |
| Sharpe, gross, unsmoothed | -0.59 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.10 / -0.70 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.07 / -0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 261% / 31% / -173% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 2.17 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0060 / -1.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.90 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / -0.19% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 40% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.04 | 0.10 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.59 | -0.41 |
| residual Sharpe after momentum and reversal | -0.10 | -0.00 |
| Sharpe, gross, returns clipped at ±30% | -0.07 | 0.05 |
| rank IC x 100 | 0.52 | 0.70 |
| IC t-stat | 2.17 | 3.41 |
| P&L t-stat, gross, unsmoothed | -1.90 | -1.43 |
| Sharpe, gross, best-net half-life | -0.04 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.19 |
| best-net half-life | 20 | 20 |
| style R² | 0.05 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.04 | **-0.10** | 0.05 | 0.01 | 0.01 |
| unsmoothed (h0) | -0.59 | -0.70 | 0.02 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.03 | 0.12 | -0.02 | -0.02 | 0.03 | 0.10 | -0.04 | -0.07 | 0.06 | -0.03 | 0.01 | -0.07 | 0.03 | 0.01 | 0.05 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | -0.59 | -2.45% | 1.15% | 9.2% |
| 2 | -0.91 | -0.41 | -1.77% | 0.86% | 6.8% |
| 5 | -0.91 | -0.44 | -1.73% | 0.76% | 6.0% |
| 10 | -0.87 | -0.44 | -1.74% | 0.69% | 5.5% |
| 20 | -0.37 | -0.04 | -0.73% | 0.44% | 3.5% |
| 40 | -0.48 | -0.17 | -0.83% | 0.33% | 2.6% |
| 60 | -0.64 | -0.32 | -1.04% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.39 | 0.48 | 0.38 | 0.35 | 0.33 | 0.23 | 0.41 | 0.35 | 0.50 | 0.34 | 0.18 | 0.11 | 0.12 | 0.01 | 0.13 | 0.18 | 0.14 | 0.26 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.13 | -0.44 | -0.76 | 0.86 | 0.32 | -0.44 | -0.76 |
| 2014 | 0.71 | -0.78 | -1.24 | 0.37 | -0.60 | -0.78 | -1.24 |
| 2015 | 0.06 | -1.33 | -1.67 | -1.12 | -1.93 | -1.33 | -1.67 |
| 2016 | 0.55 | 0.53 | 0.18 | 0.56 | -0.27 | 0.53 | 0.18 |
| 2017 | 1.21 | -0.41 | -0.81 | -0.36 | -1.08 | -0.41 | -0.81 |
| 2018 | 1.06 | 0.04 | -0.27 | -0.29 | -1.12 | 0.04 | -0.27 |
| 2019 | 1.43 | -0.05 | -0.47 | -1.17 | -2.02 | -0.05 | -0.47 |
| 2020 | -0.87 | 0.21 | -0.08 | -2.14 | -2.51 | 0.21 | -0.08 |
| 2021 | 0.24 | 1.46 | 1.11 | -0.30 | -1.01 | 1.46 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.04

- Top 1% of name-days: 261% of the gross P&L (31% of the absolute contributions); top 10 names: -173%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.14% against -0.08%).
- Against the market: long side 0.10% a year (Sharpe 0.07), short side -0.19% (Sharpe -0.11; positive = its names lagged the market); long share -113%. Raw: long 6.00%, short -6.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 496% | -0.38% | -0.29 | 0.28 |
| mid | 277% | -0.21% | -0.15 | 0.29 |
| high | -674% | 0.52% | 0.51 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 |  | -0.132% | 171.7% | 1420 |
| TSLA@2010-06-29 | TSLA | 0.095% | -124.0% | 2116 |
| X@2004-01-02 | X | 0.091% | -118.9% | 2116 |
| TLRY@2018-07-19 | TLRY | 0.088% | -114.5% | 587 |
| OSUR@2004-01-02 | OSUR | -0.079% | 102.3% | 1176 |
| ABX@2004-01-02 | GOLD | 0.073% | -94.7% | 2116 |
| BLI@2004-01-02 | BIG | -0.072% | 94.3% | 2116 |
| HRIw@2016-06-20 | HRI | 0.069% | -90.1% | 1114 |
| ACAD@2004-05-27 | ACAD | -0.067% | 87.6% | 2116 |
| PCR@2004-01-02 | TPC | 0.067% | -87.1% | 2116 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00836 | 65.4% | -0.5465% | 71.2% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00603 | 74.1% | -0.4470% | 58.2% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | -0.00950 | -45.4% | 0.4318% | -56.2% |  |
| 2015-12-08 | TXMD@2013-04-23 | TXMD | 0.01114 | 38.7% | 0.4316% | -56.2% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00586 | -72.3% | -0.4237% | 55.2% |  |
| 2016-03-28 | ALDR@2014-05-08 | ALDR | 0.00822 | 49.6% | 0.4077% | -53.1% |  |
| 2013-08-21 | INCY@2004-01-02 | INCY | -0.01166 | 33.5% | -0.3902% | 50.8% |  |
| 2018-02-02 | PI@2016-07-21 | PI | -0.00776 | -46.8% | 0.3630% | -47.3% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00546 | 65.2% | 0.3556% | -46.3% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00440 | -75.5% | 0.3326% | -43.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.59

- Top 1% of name-days: 120% of the gross P&L (45% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe -0.59 (return a year -1.15% against -1.19%).
- Against the market: long side -0.04% a year (Sharpe -0.02), short side -1.16% (Sharpe -0.69; positive = its names lagged the market); long share 3%. Raw: long 2.28%, short -3.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | -0.15% | -0.10 | 0.13 |
| mid | 114% | -1.36% | -0.97 | 0.14 |
| high | -26% | 0.31% | 0.35 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXU@2004-01-02 | LXU | 0.108% | -9.0% | 561 |
| REVG@2017-01-27 | REVG | -0.105% | 8.8% | 288 |
| ASPS@2009-08-10 | ASPS | -0.101% | 8.4% | 870 |
| ESPR@2013-06-26 | ESPR | -0.099% | 8.3% | 843 |
| AGIO@2013-07-24 | AGIO | 0.093% | -7.8% | 893 |
| CXO@2007-08-03 | CXO | -0.083% | 7.0% | 893 |
| GKOS@2015-06-25 | GKOS | -0.079% | 6.6% | 642 |
| GPRE@2006-03-15 | GPRE | -0.075% | 6.3% | 889 |
| KNL@2004-12-14 |  | 0.074% | -6.2% | 955 |
| SN@2011-12-14 | SN | -0.073% | 6.1% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.01436 | 74.1% | -1.0644% | 8.9% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.01271 | 65.2% | 0.8283% | -6.9% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.01272 | 60.8% | 0.7739% | -6.5% |  |
| 2020-03-24 | TOL@2004-01-02 | TOL | -0.01563 | 39.1% | -0.6105% | 5.1% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.00947 | -60.5% | 0.5734% | -4.8% |  |
| 2020-03-17 | PCR@2004-01-02 | TPC | 0.01247 | -45.4% | -0.5662% | 4.7% |  |
| 2020-03-24 | PBA@2012-04-02 | PBA | -0.01583 | 35.4% | -0.5606% | 4.7% |  |
| 2020-03-24 | AGS@2018-01-26 | AGS | 0.01383 | 39.1% | 0.5410% | -4.5% |  |
| 2020-03-20 | GCA@2005-09-23 | EVRI | -0.01167 | 45.3% | -0.5281% | 4.4% |  |
| 2018-08-29 | GKOS@2015-06-25 | GKOS | -0.01282 | 40.3% | -0.5169% | 4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.28 | 0.90 |

## Trials

Trials in this window, every evaluation counted: **48,414**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
