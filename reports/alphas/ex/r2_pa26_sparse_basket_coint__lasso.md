# r2_pa26_sparse_basket_coint__lasso

PA26 with the lasso's own shrunk coefficients (no refit), closer to the catalogue's penalised fit.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 95% / 12% / 6% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.55 |
| IC t-stat (Newey-West, 10 lags) | -1.41 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0017 / -1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.67 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.25 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.59% |
| daily turnover | 6.5% |
| cost-model cost a year | 2.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / 0.20% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 53% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.53 |
| residual Sharpe after momentum and reversal | 0.59 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.60 |
| rank IC x 100 | -0.17 | -0.28 |
| IC t-stat | -1.41 | -2.11 |
| P&L t-stat, gross, unsmoothed | 1.67 | 1.41 |
| Sharpe, gross, best-net half-life | 0.22 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.23 |
| best-net half-life | 20 | 20 |
| style R² | 0.65 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **0.59** | -0.20 | 0.29 | 0.46 |
| unsmoothed (h0) | 0.67 | 0.59 | -0.20 | 0.29 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.21 | -0.09 | -0.05 | 0.05 | 0.14 | -0.73 | -0.09 | -0.23 | -0.31 | 0.28 | 0.29 | 0.23 | 0.21 | -0.18 | 0.65 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.25 | 0.67 | -2.59% | 3.74% | 29.7% |
| 2 | -0.57 | 0.54 | -1.16% | 2.01% | 15.9% |
| 5 | -0.46 | 0.41 | -0.93% | 1.51% | 12.0% |
| 10 | -0.37 | 0.34 | -0.76% | 1.21% | 9.6% |
| 20 | -0.27 | 0.22 | -0.59% | 0.82% | 6.5% |
| 40 | -0.39 | -0.05 | -0.95% | 0.57% | 4.5% |
| 60 | -0.41 | -0.12 | -1.04% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.16 | -0.19 | -0.21 | -0.20 | -0.20 | -0.18 | -0.22 | -0.25 | -0.21 | -0.19 | -0.24 | -0.22 | -0.27 | -0.26 | -0.24 | -0.27 | -0.28 | -0.26 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 2.68 | 0.42 | 2.68 | 0.42 | 1.74 | 1.22 |
| 2013 | 0.06 | 0.47 | -2.71 | 0.47 | -2.71 | 0.67 | -0.04 |
| 2014 | -0.16 | -0.33 | -3.07 | -0.33 | -3.07 | 0.88 | 0.12 |
| 2015 | -0.89 | -2.12 | -4.80 | -2.12 | -4.80 | -1.47 | -2.01 |
| 2016 | 0.23 | 2.04 | -0.42 | 2.04 | -0.42 | 1.06 | 0.47 |
| 2017 | -0.14 | 0.02 | -2.55 | 0.02 | -2.55 | -0.32 | -0.96 |
| 2018 | -0.58 | -0.51 | -3.23 | -0.51 | -3.23 | -1.03 | -1.58 |
| 2019 | -0.12 | -0.30 | -2.29 | -0.30 | -2.29 | 0.00 | -0.47 |
| 2020 | -0.30 | 1.61 | 0.54 | 1.61 | 0.54 | 0.49 | 0.19 |
| 2021 | -0.18 | 1.68 | 0.10 | 1.68 | 0.10 | 0.33 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: 95% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.56% against 1.40%).
- Against the market: long side 0.49% a year (Sharpe 0.41), short side 0.92% (Sharpe 0.62; positive = its names lagged the market); long share 35%. Raw: long 8.37%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.29% | 0.26 | 0.35 |
| mid | 50% | 0.69% | 0.61 | 0.33 |
| high | 30% | 0.42% | 0.44 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 | IMMU | 0.109% | 7.8% | 511 |
| ATRO@2004-01-02 | ATRO | 0.060% | 4.2% | 1160 |
| AMC@2013-12-18 | AMC | -0.047% | -3.4% | 814 |
| AVII@2004-01-02 | SRPT | -0.046% | -3.3% | 1177 |
| CUB@2004-01-02 |  | 0.042% | 3.0% | 1401 |
| PAMT@2012-03-22 | HEAR | -0.042% | -3.0% | 474 |
| RNT@2004-01-02 | PRG | 0.041% | 2.9% | 1235 |
| NUS@2004-01-02 | NUS | -0.040% | -2.9% | 1656 |
| AQUA@2017-11-02 | AQUA | 0.040% | 2.9% | 643 |
| PCG@2004-01-02 | PCG | -0.038% | -2.7% | 1367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00834 | 99.8% | 0.8322% | 5.9% |  |
| 2020-03-24 | RNT@2004-01-02 | AAN | 0.01000 | 32.4% | 0.3237% | 2.3% |  |
| 2020-04-01 | IMMU@2004-01-02 | IMMU | -0.01221 | -24.8% | 0.3025% | 2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00148 | 193.5% | -0.2862% | -2.0% |  |
| 2020-03-24 | CDLX@2018-02-09 | CDLX | -0.00791 | 34.0% | -0.2687% | -1.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00236 | 109.7% | 0.2590% | 1.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00148 | 172.2% | -0.2553% | -1.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00264 | 95.2% | -0.2513% | -1.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00220 | 112.4% | -0.2470% | -1.8% |  |
| 2020-04-06 | COHR@2004-01-02 | COHR | 0.01509 | 13.8% | 0.2086% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.14 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **58,214**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
