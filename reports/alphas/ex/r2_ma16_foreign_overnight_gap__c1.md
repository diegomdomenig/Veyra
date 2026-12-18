# r2_ma16_foreign_overnight_gap__c1

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: close form: six-country joint exposures times the purged country moves of t-1 (closes), orthogonal to the stock's residual return of t-1.

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.94 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 11% / 11% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 3.17 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 3.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.54 |
| Sharpe, net, traded one session later | -1.36 |
| Sharpe, net of the cost model ($100M) | -3.13 |
| annual return, net of 5 bps | -2.00% |
| daily turnover | 17.9% |
| cost-model cost a year | 5.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / -0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.73 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.73 |
| residual Sharpe after momentum and reversal | 0.94 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.71 |
| rank IC x 100 | 0.27 | 0.27 |
| IC t-stat | 3.17 | 2.27 |
| P&L t-stat, gross, unsmoothed | 3.03 | 2.49 |
| Sharpe, gross, best-net half-life | 0.28 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.13 | -0.49 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.94** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.92 | 0.94 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.17 | 0.11 | 0.00 | -0.02 | 0.00 | 0.36 | 0.11 | 0.20 | 0.04 | -0.17 | -0.26 | -0.22 | -0.22 | 0.14 | 0.19 | -1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.54 | 0.92 | -15.20% | 16.37% | 129.9% |
| 2 | -6.12 | 0.79 | -9.58% | 10.54% | 83.7% |
| 5 | -3.89 | 0.73 | -6.19% | 7.09% | 56.3% |
| 10 | -2.84 | 0.45 | -4.63% | 5.12% | 40.6% |
| 20 | -2.06 | 0.28 | -3.48% | 3.70% | 29.3% |
| 40 | -1.44 | 0.25 | -2.51% | 2.69% | 21.3% |
| 60 | -1.13 | 0.28 | -2.00% | 2.26% | 17.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.09 | -0.01 | -0.02 | 0.00 | -0.09 | 0.17 | 0.02 | 0.20 | 0.01 | -0.07 | 0.09 | -0.07 | -0.07 | 0.08 | 0.00 | -0.00 | -0.03 | -0.01 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.35 | -15.11 | 0.35 | -15.11 | -0.49 | -2.68 |
| 2013 | 0.20 | 0.70 | -16.78 | 0.70 | -16.78 | 0.05 | -1.47 |
| 2014 | 0.08 | 0.52 | -14.89 | 0.52 | -14.89 | -0.11 | -1.84 |
| 2015 | 0.01 | 0.24 | -10.08 | 0.24 | -10.08 | 1.99 | 0.74 |
| 2016 | 0.22 | 0.33 | -8.34 | 0.33 | -8.34 | -2.13 | -3.91 |
| 2017 | 0.48 | 1.67 | -10.13 | 1.67 | -10.13 | -1.67 | -4.17 |
| 2018 | 0.19 | 0.64 | -12.39 | 0.64 | -12.39 | 1.47 | -0.53 |
| 2019 | 1.07 | 2.83 | -7.98 | 2.83 | -7.98 | -1.62 | -3.86 |
| 2020 | 0.09 | 0.60 | -5.74 | 0.60 | -5.74 | 1.79 | 1.12 |
| 2021 | 0.23 | 1.63 | -7.79 | 1.63 | -7.79 | 0.89 | -0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: 16% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 1.39% against 1.43%).
- Against the market: long side 1.22% a year (Sharpe 1.04), short side 0.20% (Sharpe 0.17; positive = its names lagged the market); long share 86%. Raw: long 9.10%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.39% | 0.46 | 0.30 |
| mid | 33% | 0.47% | 0.59 | 0.32 |
| high | 40% | 0.57% | 0.65 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | 0.034% | 2.4% | 2517 |
| RCL@2004-01-02 | RCL | 0.029% | 2.0% | 1654 |
| BL@2016-10-28 | BL | 0.028% | 2.0% | 648 |
| AIMT@2015-08-06 |  | -0.028% | -1.9% | 615 |
| GCO@2004-01-02 | GCO | 0.026% | 1.8% | 2517 |
| MHO@2004-01-02 | MHO | 0.026% | 1.8% | 2517 |
| RGLD@2004-01-02 | RGLD | 0.026% | 1.8% | 2517 |
| BCEI@2011-12-15 |  | -0.025% | -1.8% | 1257 |
| DAN@2008-02-01 | DAN | 0.025% | 1.7% | 2517 |
| CVLT@2006-09-22 | CVLT | 0.024% | 1.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00114 | 171.6% | -0.1953% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00065 | 230.9% | 0.1511% | 1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00088 | 172.2% | 0.1510% | 1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00096 | 146.0% | 0.1397% | 1.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00120 | 92.7% | -0.1109% | -0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00077 | 119.6% | 0.0916% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00042 | 193.5% | -0.0812% | -0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00067 | 120.1% | -0.0803% | -0.6% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | -0.00144 | 55.2% | -0.0796% | -0.6% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00124 | -64.1% | 0.0794% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.29 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **33,462**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
