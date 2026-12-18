# r2_ma16_foreign_overnight_gap__c1_plain

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: ``__c1`` not orthogonalised to the stock's residual return of t-1.

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.97 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.90 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 11% / 11% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 3.23 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 3.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.37 |
| Sharpe, net, traded one session later | -1.32 |
| Sharpe, net of the cost model ($100M) | -3.06 |
| annual return, net of 5 bps | -2.02% |
| daily turnover | 17.9% |
| cost-model cost a year | 5.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / -0.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.74 |
| residual Sharpe after momentum and reversal | 0.97 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.71 |
| rank IC x 100 | 0.28 | 0.28 |
| IC t-stat | 3.23 | 2.30 |
| P&L t-stat, gross, unsmoothed | 3.04 | 2.53 |
| Sharpe, gross, best-net half-life | 0.27 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.12 | -0.48 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.97** | 0.00 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.93 | 0.97 | 0.00 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.18 | 0.11 | 0.01 | -0.02 | -0.00 | 0.37 | 0.14 | 0.21 | 0.05 | -0.18 | -0.27 | -0.22 | -0.23 | 0.14 | 0.21 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.37 | 0.93 | -15.15% | 16.36% | 129.9% |
| 2 | -6.08 | 0.72 | -9.68% | 10.55% | 83.7% |
| 5 | -3.85 | 0.67 | -6.26% | 7.10% | 56.3% |
| 10 | -2.82 | 0.42 | -4.68% | 5.12% | 40.6% |
| 20 | -2.04 | 0.26 | -3.50% | 3.70% | 29.3% |
| 40 | -1.41 | 0.25 | -2.50% | 2.69% | 21.3% |
| 60 | -1.12 | 0.27 | -2.02% | 2.26% | 17.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.08 | -0.01 | -0.03 | 0.01 | -0.08 | 0.18 | 0.01 | 0.21 | -0.00 | -0.08 | 0.10 | -0.07 | -0.07 | 0.08 | -0.01 | 0.01 | -0.02 | -0.02 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.37 | -14.84 | 0.37 | -14.84 | -0.48 | -2.64 |
| 2013 | 0.21 | 0.68 | -16.86 | 0.68 | -16.86 | 0.14 | -1.37 |
| 2014 | 0.05 | 0.39 | -15.01 | 0.39 | -15.01 | -0.10 | -1.84 |
| 2015 | 0.03 | 0.36 | -9.70 | 0.36 | -9.70 | 1.94 | 0.74 |
| 2016 | 0.26 | 0.45 | -8.13 | 0.45 | -8.13 | -1.92 | -3.69 |
| 2017 | 0.50 | 1.78 | -9.95 | 1.78 | -9.95 | -1.64 | -4.18 |
| 2018 | 0.21 | 0.76 | -12.26 | 0.76 | -12.26 | 1.57 | -0.45 |
| 2019 | 1.07 | 2.78 | -7.94 | 2.78 | -7.94 | -1.62 | -3.86 |
| 2020 | 0.08 | 0.44 | -5.78 | 0.44 | -5.78 | 1.67 | 1.02 |
| 2021 | 0.22 | 1.65 | -7.44 | 1.65 | -7.44 | 0.63 | -0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: 21% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.40% against 1.46%).
- Against the market: long side 1.24% a year (Sharpe 1.04), short side 0.22% (Sharpe 0.19; positive = its names lagged the market); long share 85%. Raw: long 9.11%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.42% | 0.50 | 0.30 |
| mid | 32% | 0.46% | 0.58 | 0.32 |
| high | 39% | 0.57% | 0.66 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | 0.031% | 2.1% | 2517 |
| BL@2016-10-28 | BL | 0.028% | 1.9% | 648 |
| AIMT@2015-08-06 |  | -0.027% | -1.9% | 628 |
| RCL@2004-01-02 | RCL | 0.026% | 1.8% | 2013 |
| MHO@2004-01-02 | MHO | 0.026% | 1.8% | 2517 |
| RGLD@2004-01-02 | RGLD | 0.026% | 1.8% | 2517 |
| GCO@2004-01-02 | GCO | 0.025% | 1.7% | 2517 |
| BCEI@2011-12-15 |  | -0.024% | -1.7% | 1275 |
| DAN@2008-02-01 | DAN | 0.024% | 1.7% | 2517 |
| PLT@2004-01-02 | POLY | 0.024% | 1.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00111 | 171.6% | -0.1897% | -1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00093 | 172.2% | 0.1596% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1400% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00092 | 146.0% | 0.1345% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00048 | 193.5% | -0.0933% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00077 | 119.6% | 0.0916% | 0.6% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00124 | -64.1% | 0.0796% | 0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00066 | 120.1% | -0.0790% | -0.5% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00111 | 69.6% | -0.0776% | -0.5% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00091 | 84.2% | 0.0768% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.30 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **34,288**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
