# r2_ps56_rev_gate_ac_lag__1530_k2

Z_2 to 15:30 times clip(mean(rho_1, rho_2))/0.3.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.55 |
| IC t-stat (Newey-West, 10 lags) | 4.59 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 4.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.97 |
| Sharpe, net, traded one session later | -0.76 |
| Sharpe, net of the cost model ($100M) | -2.74 |
| annual return, net of 5 bps | -0.97% |
| daily turnover | 13.9% |
| cost-model cost a year | 4.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.81 | 0.69 |
| residual Sharpe after momentum and reversal | 0.91 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.74 |
| rank IC x 100 | 0.25 | 0.27 |
| IC t-stat | 4.59 | 4.41 |
| P&L t-stat, gross, unsmoothed | 2.76 | 2.58 |
| Sharpe, gross, best-net half-life | 0.69 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 | -0.66 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.81 | **0.91** | -0.00 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.81 | 0.91 | -0.00 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.04 | -0.04 | 0.05 | -0.02 | -0.02 | -0.16 | 0.04 | 0.01 | -0.06 | 0.01 | 0.02 | -0.00 | -0.03 | 0.03 | 0.07 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.97 | 0.81 | -10.48% | 11.30% | 89.6% |
| 2 | -5.18 | 0.40 | -7.18% | 7.48% | 59.4% |
| 5 | -3.80 | 0.24 | -5.18% | 5.25% | 41.7% |
| 10 | -2.65 | 0.39 | -3.59% | 3.87% | 30.7% |
| 20 | -1.63 | 0.60 | -2.24% | 2.81% | 22.3% |
| 40 | -0.90 | 0.70 | -1.30% | 2.07% | 16.4% |
| 60 | -0.65 | 0.69 | -0.97% | 1.76% | 13.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | -0.05 | 0.05 | 0.01 | -0.14 | -0.10 | -0.05 | 0.06 | -0.04 | -0.06 | 0.01 | 0.03 | 0.02 | -0.00 | 0.02 | 0.01 | 0.00 | 0.03 | 0.06 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 3.15 | -9.84 | 3.15 | -9.84 | 3.41 | 1.84 |
| 2013 | 0.28 | 1.56 | -12.13 | 1.56 | -12.13 | 1.08 | -0.94 |
| 2014 | 0.40 | 2.07 | -10.29 | 2.07 | -10.29 | 1.14 | -0.22 |
| 2015 | 0.02 | -0.17 | -11.50 | -0.17 | -11.50 | -0.54 | -1.96 |
| 2016 | -0.07 | -0.42 | -10.33 | -0.42 | -10.33 | 0.33 | -1.24 |
| 2017 | 0.05 | -1.14 | -14.86 | -1.14 | -14.86 | -0.00 | -1.78 |
| 2018 | 0.51 | 3.62 | -8.50 | 3.62 | -8.50 | 1.21 | -0.24 |
| 2019 | 0.36 | 0.96 | -10.42 | 0.96 | -10.42 | 0.46 | -0.73 |
| 2020 | 0.29 | 0.39 | -3.70 | 0.39 | -3.70 | 0.81 | -0.10 |
| 2021 | 0.09 | 0.57 | -8.26 | 0.57 | -8.26 | -0.41 | -1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.81

- Top 1% of name-days: -3% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.02% against 1.07%).
- Against the market: long side 0.31% a year (Sharpe 0.42), short side 0.75% (Sharpe 0.99; positive = its names lagged the market); long share 29%. Raw: long 8.20%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 1.00% | 1.31 | 0.33 |
| mid | 11% | 0.12% | 0.16 | 0.33 |
| high | -5% | -0.05% | -0.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOLI@2008-08-01 | HOLI | 0.036% | 3.4% | 2390 |
| RAD@2004-01-02 | RAD | 0.033% | 3.1% | 1488 |
| RRGB@2004-01-02 | RRGB | 0.031% | 2.9% | 2517 |
| CD@2004-01-02 | CAR | 0.029% | 2.7% | 2517 |
| CLVS@2011-11-16 | CLVS | -0.028% | -2.6% | 1913 |
| ICPT@2012-10-11 | ICPT | 0.027% | 2.6% | 2013 |
| CONN@2004-01-02 | CONN | -0.027% | -2.6% | 1970 |
| GEB@2004-01-02 | INO | -0.027% | -2.5% | 1305 |
| PLCE@2004-01-02 | PLCE | -0.025% | -2.3% | 2517 |
| ZAGG@2009-11-10 | ZAGG | 0.025% | 2.3% | 1087 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00075 | 281.1% | 0.2114% | 2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00104 | 134.8% | 0.1407% | 1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00089 | 145.0% | 0.1296% | 1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 130.4% | 0.1264% | 1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00081 | 146.0% | -0.1185% | -1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00097 | 121.7% | 0.1177% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00059 | 193.5% | -0.1142% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00048 | 230.9% | 0.1104% | 1.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00095 | 110.5% | -0.1049% | -1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00080 | 130.0% | -0.1042% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.23 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **67,195**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
