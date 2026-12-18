# r2_fq29_cash_backing_3y__persist

Among firms with positive 12-quarter net income: the share of the three trailing years in which free cash flow covered net income (persistent cash backing).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.69 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 12% / -10% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.68 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 19% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / 0.47% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 62% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.61 |
| residual Sharpe after momentum and reversal | 0.67 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.64 |
| rank IC x 100 | 0.18 | 0.22 |
| IC t-stat | 2.68 | 3.03 |
| P&L t-stat, gross, unsmoothed | 2.23 | 1.96 |
| Sharpe, gross, best-net half-life | 0.66 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.17 |
| best-net half-life | 60 | 0 |
| style R² | 0.05 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.67** | 0.03 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.68 | 0.67 | 0.03 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.08 | -0.01 | 0.01 | 0.02 | -0.02 | 0.10 | 0.04 | 0.02 | 0.05 | -0.12 | -0.17 | -0.08 | -0.08 | 0.04 | 0.05 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.68 | 0.20% | 0.34% | 2.7% |
| 2 | 0.14 | 0.61 | 0.16% | 0.30% | 2.4% |
| 5 | 0.13 | 0.58 | 0.15% | 0.29% | 2.3% |
| 10 | 0.15 | 0.60 | 0.18% | 0.28% | 2.2% |
| 20 | 0.19 | 0.62 | 0.22% | 0.26% | 2.1% |
| 40 | 0.23 | 0.65 | 0.27% | 0.25% | 2.0% |
| 60 | 0.24 | 0.66 | 0.29% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.17 | 0.15 | 0.14 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.14 | 0.13 | 0.13 | 0.13 | 0.14 | 0.14 | 0.14 | 0.15 | 0.15 | 0.15 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 1.10 | 0.54 | 1.10 | 0.54 | 0.96 | 0.50 |
| 2013 | 0.17 | 1.53 | 0.95 | 1.53 | 0.95 | 1.36 | 0.90 |
| 2014 | 0.79 | 2.03 | 1.51 | 2.03 | 1.51 | 2.03 | 1.59 |
| 2015 | 0.34 | 1.93 | 1.36 | 1.93 | 1.36 | 2.15 | 1.69 |
| 2016 | 0.14 | -0.27 | -0.72 | -0.27 | -0.72 | -0.18 | -0.55 |
| 2017 | 0.20 | 0.79 | 0.21 | 0.79 | 0.21 | 0.37 | -0.09 |
| 2018 | 0.10 | 0.23 | -0.27 | 0.23 | -0.27 | 0.36 | -0.05 |
| 2019 | -0.12 | 0.54 | 0.04 | 0.54 | 0.04 | 0.11 | -0.30 |
| 2020 | -0.20 | -0.97 | -1.44 | -0.97 | -1.44 | -0.68 | -1.06 |
| 2021 | 0.10 | 0.99 | 0.52 | 0.99 | 0.52 | 1.16 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: 33% of the gross P&L (12% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 0.81% against 0.80%).
- Against the market: long side 0.45% a year (Sharpe 0.31), short side 0.36% (Sharpe 0.24; positive = its names lagged the market); long share 56%. Raw: long 8.31%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.35% | 0.48 | 0.29 |
| mid | 18% | 0.14% | 0.20 | 0.31 |
| high | 38% | 0.31% | 0.44 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.057% | 7.2% | 2400 |
| TTD@2016-09-21 | TTD | -0.054% | -6.8% | 1070 |
| ABFS@2004-01-02 | ARCB | 0.051% | 6.5% | 2047 |
| LE@2014-04-07 | LE | -0.048% | -6.0% | 953 |
| ADPT@2014-06-25 | ADPT | 0.047% | 5.9% | 420 |
| HEI@2004-01-02 | HEI | 0.046% | 5.8% | 2517 |
| MU@2004-01-02 | MU | -0.046% | -5.8% | 2375 |
| FTAI@2015-05-15 | FTAI | -0.046% | -5.7% | 442 |
| RUN@2015-08-05 | RUN | -0.045% | -5.7% | 999 |
| BOOT@2014-10-30 | BOOT | -0.045% | -5.6% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00174 | 146.0% | -0.2544% | -3.2% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | -0.00237 | 58.6% | -0.1390% | -1.8% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00127 | 108.3% | 0.1378% | 1.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00200 | 68.6% | 0.1373% | 1.7% |  |
| 2017-09-21 | CCC@2004-01-02 | CCC | -0.00204 | 62.1% | -0.1267% | -1.6% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00183 | -64.1% | 0.1175% | 1.5% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | -0.00179 | 65.4% | -0.1168% | -1.5% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.00199 | -57.2% | 0.1137% | 1.4% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00163 | -68.0% | 0.1108% | 1.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00120 | 89.7% | -0.1077% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.15 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **51,774**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
