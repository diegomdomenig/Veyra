# r2_fs78_opinc_reclass_shift__down

Downward leg only: +|ro| for downward recasts, other names 0.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.59** |
| Sharpe, gross, unsmoothed | -0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.57 / -0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.54 / -0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 129% / 55% / 110% |
| rank IC (1 session ahead), mean | 0.0176 |
| IC information ratio, annualised | 2.05 |
| IC t-stat (Newey-West, 10 lags) | 2.43 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0114 / 0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.86 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.68 |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | -3.30% |
| daily turnover | 2.5% |
| cost-model cost a year | 2.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -4.34% / 1.47% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 31% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.59 | -0.47 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.59 | -0.47 |
| residual Sharpe after momentum and reversal | -0.57 | -0.43 |
| Sharpe, gross, returns clipped at ±30% | -0.54 | -0.43 |
| rank IC x 100 | 1.76 | 1.05 |
| IC t-stat | 2.43 | 2.34 |
| P&L t-stat, gross, unsmoothed | -0.86 | -0.70 |
| Sharpe, gross, best-net half-life | -0.59 | -0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 | -0.54 |
| best-net half-life | 2 | 0 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.59 | **-0.57** | -0.10 | 0.04 | 0.02 |
| unsmoothed (h0) | -0.59 | -0.57 | -0.10 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.06 | -0.02 | 0.03 | -0.06 | 0.05 | -0.09 | 0.03 | 0.05 | -0.05 | 0.03 | 0.07 | -0.02 | -0.00 | -0.07 | 0.04 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.59 | -3.12% | 0.33% | 2.6% |
| 2 | -0.68 | -0.59 | -3.30% | 0.32% | 2.5% |
| 5 | -0.79 | -0.71 | -3.91% | 0.32% | 2.6% |
| 10 | -0.74 | -0.66 | -3.80% | 0.29% | 2.3% |
| 20 | -0.95 | -0.87 | -5.13% | 0.34% | 2.7% |
| 40 | -1.18 | -1.09 | -6.76% | 0.35% | 2.8% |
| 60 | -0.99 | -0.89 | -5.76% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.76 | 2.10 | 2.12 | 2.36 | 2.29 | 2.24 | 2.19 | 1.90 | 2.08 | 2.39 | 1.92 | 1.52 | 1.73 | 2.03 | 2.15 | 2.21 | 1.86 | 1.77 | 1.80 | 1.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -10.58 | 1.47 | 1.41 | 1.47 | 1.41 | -0.43 | -0.52 |
| 2023 | 1.94 | -1.00 | -1.11 | -1.00 | -1.11 | -0.76 | -0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.59

- Top 1% of name-days: 129% of the gross P&L (55% of the absolute contributions); top 10 names: 110%.
- Returns clipped at ±30%: gross Sharpe -0.54 (return a year -2.48% against -2.69%).
- Against the market: long side -3.03% a year (Sharpe -0.60), short side 0.34% (Sharpe 0.18; positive = its names lagged the market); long share 112%. Raw: long -2.22%, short -0.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | -2.26% | -0.95 | 0.14 |
| mid | 42% | -1.14% | -0.46 | 0.14 |
| high | -26% | 0.71% | 0.24 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRVI@2020-11-20 | MRVI | -2.193% | 81.4% | 201 |
| MARA@2014-07-28 | MARA | 1.861% | -69.1% | 201 |
| FMC@2004-01-02 | FMC | -1.510% | 56.0% | 201 |
| COMM@2013-10-25 | COMM | -1.369% | 50.8% | 69 |
| NANO@2004-01-02 | ONTO | 1.121% | -41.6% | 201 |
| ARVN@2018-09-27 | ARVN | -0.876% | 32.5% | 201 |
| LILAK@2015-07-02 | LILAK | -0.558% | 20.7% | 201 |
| CLSK@2020-01-24 | CLSK | 0.520% | -19.3% | 42 |
| VAL@2021-05-03 | VAL | 0.478% | -17.8% | 201 |
| ASTE@2004-01-02 | ASTE | -0.430% | 16.0% | 201 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-08 | MRVI@2020-11-20 | MRVI | 0.04628 | -31.7% | -1.4665% | 27.4% |  |
| 2023-11-01 | ASTE@2004-01-02 | ASTE | 0.04770 | -22.2% | -1.0590% | 19.8% |  |
| 2023-03-13 | MARA@2014-07-28 | MARA | 0.03980 | 25.7% | 1.0229% | -19.1% |  |
| 2023-08-09 | ARRY@2020-10-15 | ARRY | 0.03874 | 24.0% | 0.9318% | -17.4% |  |
| 2022-11-11 | CDLX@2018-02-09 | CDLX | 0.03880 | 23.1% | 0.8965% | -16.7% |  |
| 2023-11-08 | ARRY@2020-10-15 | ARRY | 0.04149 | -17.6% | -0.7309% | 13.6% |  |
| 2023-12-13 | CLSK@2020-01-24 | CLSK | 0.04343 | 16.8% | 0.7300% | -13.6% |  |
| 2023-12-04 | CLSK@2020-01-24 | CLSK | 0.04371 | 16.1% | 0.7037% | -13.1% |  |
| 2023-08-09 | LILAK@2015-07-02 | LILAK | 0.04177 | 16.5% | 0.6895% | -12.9% |  |
| 2023-12-29 | CLSK@2020-01-24 | CLSK | 0.04289 | -15.9% | -0.6805% | 12.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 2.08 | 1.44 | 0.82 |

## Trials

Trials in this window, every evaluation counted: **2,864**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
