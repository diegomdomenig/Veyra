# r2_ma16_foreign_overnight_gap__fxi

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: FXI alone (OLS exposure to purged FXI) times its overnight shock, orthogonal to e_on.

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 10% / 16% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.95 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.94 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.70 |
| Sharpe, net, traded one session later | -1.49 |
| Sharpe, net of the cost model ($100M) | -3.04 |
| annual return, net of 5 bps | -2.12% |
| daily turnover | 11.9% |
| cost-model cost a year | 4.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / -0.85% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.61 | 0.52 |
| residual Sharpe after momentum and reversal | 0.76 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.55 |
| rank IC x 100 | 0.19 | 0.24 |
| IC t-stat | 1.95 | 1.81 |
| P&L t-stat, gross, unsmoothed | 1.94 | 1.63 |
| Sharpe, gross, best-net half-life | -0.23 | -0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.33 | -1.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.61 | **0.76** | -0.04 | -0.05 | 0.03 |
| unsmoothed (h0) | 0.61 | 0.76 | -0.04 | -0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.03 | -0.13 | -0.08 | 0.06 | -0.12 | -0.14 | 0.12 | -0.05 | 0.00 | 0.10 | -0.05 | 0.02 | -0.01 | -0.20 | 0.10 | -1.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.70 | 0.61 | -11.86% | 12.57% | 99.7% |
| 2 | -4.76 | 0.45 | -8.34% | 8.82% | 70.0% |
| 5 | -3.75 | -0.07 | -6.41% | 6.04% | 47.9% |
| 10 | -3.27 | -0.34 | -5.39% | 4.60% | 36.5% |
| 20 | -2.65 | -0.40 | -4.17% | 3.30% | 26.2% |
| 40 | -1.80 | -0.38 | -2.79% | 1.96% | 15.5% |
| 60 | -1.33 | -0.23 | -2.12% | 1.50% | 11.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.18 | 0.11 | -0.10 | -0.16 | -0.08 | -0.02 | 0.08 | 0.02 | -0.08 | 0.03 | 0.07 | -0.09 | 0.01 | 0.01 | 0.03 | 0.06 | -0.13 | -0.02 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.81 | -9.27 | 0.81 | -9.27 | -1.18 | -2.91 |
| 2013 | 0.31 | 1.24 | -8.36 | 1.24 | -8.36 | 0.37 | -0.91 |
| 2014 | 0.16 | 1.39 | -8.00 | 1.39 | -8.00 | -0.06 | -1.46 |
| 2015 | 0.09 | 0.07 | -10.14 | 0.07 | -10.14 | 1.72 | 0.03 |
| 2016 | 0.22 | 1.53 | -6.60 | 1.53 | -6.60 | -0.47 | -2.09 |
| 2017 | -0.07 | -0.65 | -9.13 | -0.65 | -9.13 | 0.13 | -0.98 |
| 2018 | 0.47 | 1.47 | -6.40 | 1.47 | -6.40 | -0.38 | -1.31 |
| 2019 | 0.48 | 0.67 | -5.19 | 0.67 | -5.19 | -1.07 | -2.16 |
| 2020 | 0.51 | 1.31 | -3.69 | 1.31 | -3.69 | -0.12 | -1.06 |
| 2021 | -0.42 | -0.92 | -7.15 | -0.92 | -7.15 | -0.86 | -1.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.61

- Top 1% of name-days: 22% of the gross P&L (10% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.00% against 0.96%).
- Against the market: long side 0.85% a year (Sharpe 0.69), short side 0.10% (Sharpe 0.09; positive = its names lagged the market); long share 89%. Raw: long 8.73%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.27% | 0.38 | 0.30 |
| mid | 31% | 0.29% | 0.41 | 0.33 |
| high | 41% | 0.40% | 0.49 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCR@2004-01-02 | TPC | 0.033% | 3.4% | 2516 |
| JWN@2004-01-02 | JWN | -0.029% | -3.0% | 2516 |
| LEA@2009-11-20 | LEA | 0.028% | 3.0% | 2474 |
| HUN@2005-02-11 | HUN | 0.027% | 2.8% | 2516 |
| CENX@2004-01-02 | CENX | 0.026% | 2.7% | 1971 |
| BWA@2004-01-02 | BWA | 0.026% | 2.7% | 2516 |
| UNFI@2004-01-02 | UNFI | -0.025% | -2.6% | 2516 |
| LXU@2004-01-02 | LXU | 0.024% | 2.5% | 1591 |
| LL@2007-11-09 | LL | 0.023% | 2.4% | 2074 |
| CCw@2015-06-19 | CC | 0.023% | 2.4% | 1068 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00077 | 193.5% | -0.1482% | -1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00130 | 95.2% | -0.1239% | -1.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00091 | 119.6% | 0.1084% | 1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00075 | 134.8% | 0.1013% | 1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00081 | 120.1% | -0.0969% | -1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00079 | 121.7% | 0.0965% | 1.0% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00138 | -64.1% | 0.0887% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00038 | 230.9% | 0.0882% | 0.9% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00143 | -61.3% | 0.0873% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 130.4% | -0.0866% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.24 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **33,406**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
