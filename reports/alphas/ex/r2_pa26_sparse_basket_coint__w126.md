# r2_pa26_sparse_basket_coint__w126

PA26 with candidates, fit and spread sd over 126 sessions instead of 252.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.07 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 14% / 24% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.06 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.72 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.62 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -1.29 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 7.7% |
| cost-model cost a year | 2.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 0.20% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 50% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.92 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.97 | 0.92 |
| residual Sharpe after momentum and reversal | 0.72 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 1.01 |
| rank IC x 100 | -0.01 | -0.06 |
| IC t-stat | -0.06 | -0.56 |
| P&L t-stat, gross, unsmoothed | 2.72 | 2.39 |
| Sharpe, gross, best-net half-life | 0.33 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.31 |
| best-net half-life | 20 | 20 |
| style R² | 0.47 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.97 | **0.72** | -0.07 | 0.32 | 0.32 |
| unsmoothed (h0) | 0.97 | 0.72 | -0.07 | 0.32 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.23 | -0.07 | -0.10 | 0.08 | 0.13 | -0.57 | -0.20 | -0.18 | -0.30 | 0.23 | 0.26 | 0.22 | 0.18 | -0.13 | 0.47 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.62 | 0.97 | -3.50% | 5.36% | 42.5% |
| 2 | -0.64 | 0.97 | -1.22% | 2.83% | 22.5% |
| 5 | -0.61 | 0.69 | -1.07% | 2.02% | 16.0% |
| 10 | -0.48 | 0.52 | -0.81% | 1.44% | 11.4% |
| 20 | -0.38 | 0.33 | -0.65% | 0.97% | 7.7% |
| 40 | -0.42 | 0.07 | -0.78% | 0.66% | 5.2% |
| 60 | -0.58 | -0.17 | -1.13% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.03 | -0.08 | -0.08 | -0.03 | 0.02 | -0.02 | -0.04 | -0.11 | -0.10 | -0.07 | -0.10 | -0.09 | -0.14 | -0.17 | -0.18 | -0.19 | -0.15 | -0.20 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 2.96 | -0.53 | 2.96 | -0.53 | 2.33 | 1.58 |
| 2013 | -0.00 | 0.07 | -4.77 | 0.07 | -4.77 | 0.65 | -0.37 |
| 2014 | -0.18 | 0.29 | -3.74 | 0.29 | -3.74 | -0.27 | -1.14 |
| 2015 | -0.02 | 1.63 | -2.18 | 1.63 | -2.18 | -1.63 | -2.45 |
| 2016 | 0.35 | 2.66 | -0.93 | 2.66 | -0.93 | 2.36 | 1.53 |
| 2017 | 0.12 | 0.19 | -4.28 | 0.19 | -4.28 | -0.51 | -1.50 |
| 2018 | -0.42 | 0.53 | -3.38 | 0.53 | -3.38 | -0.05 | -0.87 |
| 2019 | -0.17 | -0.68 | -3.96 | -0.68 | -3.96 | -0.20 | -0.95 |
| 2020 | -0.16 | 1.47 | 0.29 | 1.47 | 0.29 | 0.27 | -0.14 |
| 2021 | -0.06 | 1.08 | -1.70 | 1.08 | -1.70 | 0.31 | -0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.97

- Top 1% of name-days: 66% of the gross P&L (14% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.23% against 2.11%).
- Against the market: long side 1.46% a year (Sharpe 1.06), short side 0.65% (Sharpe 0.49; positive = its names lagged the market); long share 69%. Raw: long 9.35%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.27% | 0.23 | 0.33 |
| mid | 58% | 1.23% | 0.96 | 0.33 |
| high | 29% | 0.61% | 0.52 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SEDG@2015-03-26 | SEDG | 0.105% | 5.0% | 963 |
| BE@2018-07-25 | BE | 0.093% | 4.4% | 373 |
| ISRG@2004-01-02 | ISRG | 0.085% | 4.0% | 1104 |
| AGIO@2013-07-24 | AGIO | 0.077% | 3.7% | 1037 |
| CVNA@2017-04-28 | CVNA | 0.077% | 3.6% | 457 |
| SGMS@2004-01-02 | SGMS | 0.075% | 3.6% | 1249 |
| MATW@2004-01-02 | MATW | 0.069% | 3.3% | 1404 |
| COMM@2013-10-25 | COMM | -0.068% | -3.3% | 852 |
| HZNP@2011-07-28 | HZNP | 0.063% | 3.0% | 1062 |
| ICPT@2012-10-11 | ICPT | -0.060% | -2.9% | 1039 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | VECO@2004-01-02 | VECO | 0.04635 | 15.5% | 0.7204% | 3.4% |  |
| 2020-03-24 | COMM@2013-10-25 | COMM | -0.02914 | 24.5% | -0.7138% | -3.4% |  |
| 2020-04-06 | WDC@2004-01-02 | WDC | -0.04907 | 13.3% | -0.6550% | -3.1% |  |
| 2020-03-24 | VNE@2018-07-02 | VNE | 0.01877 | 31.3% | 0.5883% | 2.8% |  |
| 2020-04-06 | KMT@2004-01-02 | KMT | -0.03395 | 17.2% | -0.5833% | -2.8% |  |
| 2020-03-20 | SGMS@2004-01-02 | SGMS | 0.01416 | 40.8% | 0.5772% | 2.7% |  |
| 2020-03-26 | JBTw@2008-07-18 | JBT | -0.03680 | 14.4% | -0.5296% | -2.5% |  |
| 2020-03-24 | Z@2011-07-20 | Z | 0.02782 | 17.9% | 0.4990% | 2.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00176 | 281.1% | -0.4943% | -2.3% |  |
| 2020-04-06 | EPAM@2012-02-08 | EPAM | -0.03431 | 14.1% | -0.4854% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | 0.12 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **60,748**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
