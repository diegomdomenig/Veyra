# r2_ps62_weekly_lag_cont__perp

Main net of the 1-month move: residual of a cross-sectional OLS of the M = 4 weekly mean on the mean z over lags 2 .. 21.

Family PS, catalogue idea PS62; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.31 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 10% / 25% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 0.59 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.92 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.38 |
| Sharpe, net, traded one session later | -3.04 |
| Sharpe, net of the cost model ($100M) | -8.91 |
| annual return, net of 5 bps | -5.52% |
| daily turnover | 40.8% |
| cost-model cost a year | 17.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.59% / 1.43% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | -0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.35 | -0.04 |
| residual Sharpe after momentum and reversal | 0.35 | -0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | -0.05 |
| rank IC x 100 | 0.13 | -0.06 |
| IC t-stat | 0.59 | -0.14 |
| P&L t-stat, gross, unsmoothed | 0.51 | -0.05 |
| Sharpe, gross, best-net half-life | -0.06 | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.92 | -2.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.35 | **0.35** | -0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.35 | 0.35 | -0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.16 | -0.04 | -0.01 | -0.05 | 0.10 | -0.11 | -0.30 | 0.08 | -0.18 | 0.04 | 0.12 | 0.07 | 0.07 | 0.03 | 0.16 | -3.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.38 | 0.35 | -18.58% | 19.11% | 151.6% |
| 2 | -8.14 | -0.60 | -18.08% | 16.49% | 130.9% |
| 5 | -7.29 | -0.97 | -15.99% | 13.61% | 108.0% |
| 10 | -6.22 | -1.10 | -13.25% | 10.66% | 84.6% |
| 20 | -5.01 | -1.02 | -10.34% | 7.98% | 63.3% |
| 40 | -3.70 | -0.66 | -7.57% | 5.98% | 47.4% |
| 60 | -2.92 | -0.06 | -5.52% | 5.15% | 40.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | -0.13 | -0.73 | 0.20 | 0.31 | 0.25 | -0.29 | -0.45 | 0.23 | 0.08 | 0.23 | -0.20 | -0.27 | -0.09 | 0.26 | 0.21 | -0.33 | 0.03 | -0.16 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.41 | -1.47 | -8.94 | -1.47 | -8.94 | -1.25 | -4.10 |
| 2023 | 0.67 | 3.11 | -8.13 | 3.11 | -8.13 | 1.22 | -1.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.35

- Top 1% of name-days: 51% of the gross P&L (10% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.66% against 0.77%).
- Against the market: long side 0.84% a year (Sharpe 0.70), short side -0.04% (Sharpe -0.03; positive = its names lagged the market); long share 105%. Raw: long 1.75%, short -0.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 112% | 0.87% | 0.77 | 0.34 |
| mid | 1% | 0.01% | 0.01 | 0.34 |
| high | -13% | -0.10% | -0.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | 0.168% | 21.6% | 81 |
| SNTA@2007-02-06 | MDGL | -0.164% | -21.1% | 501 |
| MARA@2014-07-28 | MARA | -0.108% | -13.9% | 481 |
| CVNA@2017-04-28 | CVNA | 0.106% | 13.7% | 481 |
| SI@2019-11-07 | SI | 0.101% | 13.0% | 314 |
| NGM@2019-04-04 | NGM | 0.085% | 10.9% | 291 |
| APLS@2017-11-09 | APLS | 0.082% | 10.5% | 501 |
| MSTR@2004-01-02 | MSTR | -0.075% | -9.7% | 501 |
| Z@2011-07-20 | Z | -0.072% | -9.2% | 501 |
| UPST@2020-12-16 | UPST | 0.070% | 9.0% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00117 | 259.7% | 0.3032% | 19.7% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00079 | 268.1% | -0.2106% | -13.7% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00111 | 124.8% | 0.1388% | 9.0% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00167 | -80.6% | 0.1350% | 8.8% | yes |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00060 | 198.9% | 0.1203% | 7.8% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00105 | 75.9% | -0.0795% | -5.2% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00110 | 71.8% | -0.0789% | -5.1% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00095 | 82.5% | -0.0782% | -5.1% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00112 | 69.3% | -0.0776% | -5.0% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00111 | 66.5% | -0.0735% | -4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.02 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **5,272**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
