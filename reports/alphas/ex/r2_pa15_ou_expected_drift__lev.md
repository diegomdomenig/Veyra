# r2_pa15_ou_expected_drift__lev

Reversal leg of the OU gap: (window mean of X - X_last) / sigma_e on the names with a valid fit.

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.01** |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.03 / 1.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.04 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 11% / -1% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.24 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.48 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 7.1% |
| cost-model cost a year | 2.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / 0.79% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.01 | 0.79 |
| residual Sharpe after momentum and reversal | 1.03 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 0.81 |
| rank IC x 100 | -0.03 | -0.09 |
| IC t-stat | -0.24 | -0.58 |
| P&L t-stat, gross, unsmoothed | 2.48 | 2.24 |
| Sharpe, gross, best-net half-life | 0.76 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.31 |
| best-net half-life | 5 | 5 |
| style R² | 0.57 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.01 | **1.03** | -0.25 | 0.44 | 0.55 |
| unsmoothed (h0) | 1.01 | 1.03 | -0.25 | 0.44 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.33 | -0.04 | -0.11 | 0.07 | 0.25 | -0.51 | -0.36 | -0.12 | -0.34 | 0.23 | 0.30 | 0.23 | 0.22 | -0.11 | 0.57 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 1.01 | -0.67% | 3.17% | 25.2% |
| 2 | 0.33 | 0.92 | 0.90% | 1.34% | 10.6% |
| 5 | 0.33 | 0.76 | 0.90% | 0.90% | 7.1% |
| 10 | 0.20 | 0.54 | 0.55% | 0.69% | 5.5% |
| 20 | 0.04 | 0.31 | 0.11% | 0.56% | 4.5% |
| 40 | -0.12 | 0.10 | -0.41% | 0.48% | 3.8% |
| 60 | -0.21 | -0.01 | -0.73% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | -0.03 | -0.09 | -0.11 | -0.10 | -0.13 | -0.14 | -0.18 | -0.18 | -0.19 | -0.25 | -0.24 | -0.24 | -0.25 | -0.24 | -0.26 | -0.29 | -0.29 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 2.68 | 0.95 | 2.68 | 0.95 | 2.33 | 1.79 |
| 2013 | -0.04 | -0.04 | -2.33 | -0.04 | -2.33 | -0.39 | -1.07 |
| 2014 | 0.03 | 0.03 | -2.07 | 0.03 | -2.07 | 0.19 | -0.47 |
| 2015 | -0.79 | -1.07 | -2.77 | -1.07 | -2.77 | -1.28 | -1.79 |
| 2016 | 0.47 | 2.14 | 0.33 | 2.14 | 0.33 | 2.59 | 2.01 |
| 2017 | -0.07 | 0.08 | -1.99 | 0.08 | -1.99 | -0.03 | -0.64 |
| 2018 | -0.64 | -0.23 | -2.04 | -0.23 | -2.04 | -1.00 | -1.53 |
| 2019 | 0.11 | 1.02 | -0.61 | 1.02 | -0.61 | 1.43 | 0.92 |
| 2020 | 0.15 | 2.11 | 1.51 | 2.11 | 1.51 | 1.56 | 1.34 |
| 2021 | -0.05 | 1.96 | 0.73 | 1.96 | 0.73 | 1.28 | 0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.01

- Top 1% of name-days: 80% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 2.81% against 2.75%).
- Against the market: long side 1.40% a year (Sharpe 1.03), short side 1.36% (Sharpe 0.93; positive = its names lagged the market); long share 51%. Raw: long 9.28%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.78% | 0.79 | 0.33 |
| mid | 39% | 1.07% | 1.00 | 0.33 |
| high | 33% | 0.90% | 0.70 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.031% | 1.1% | 2450 |
| GLNG@2004-01-02 | GLNG | 0.030% | 1.1% | 2414 |
| MGNX@2013-10-10 | MGNX | 0.028% | 1.0% | 1392 |
| CLVS@2011-11-16 | CLVS | -0.026% | -0.9% | 1638 |
| BOOT@2014-10-30 | BOOT | -0.026% | -0.9% | 1305 |
| WLL@2004-01-02 | WLL | -0.026% | -0.9% | 1762 |
| TDSC@2004-01-02 | DDD | -0.023% | -0.9% | 2260 |
| FSLR@2006-11-17 | FSLR | -0.023% | -0.8% | 2354 |
| MNK@2013-07-01 | MNK | -0.023% | -0.8% | 1128 |
| INSM@2004-01-02 | INSM | 0.023% | 0.8% | 1928 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00101 | 193.5% | -0.1960% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00114 | 170.8% | 0.1949% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00131 | 109.7% | 0.1436% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00100 | 130.0% | 0.1302% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00099 | 130.4% | 0.1296% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00102 | 112.4% | -0.1146% | -0.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00095 | 120.1% | -0.1138% | -0.4% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00132 | 74.1% | -0.0978% | -0.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00113 | 83.0% | 0.0940% | 0.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00092 | 99.8% | 0.0922% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.05 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **29,276**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
