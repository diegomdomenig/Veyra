# r2_ps31_ats_signed_move__1530_reg

PS31 at 15:30 over day t, t-1, t-2 with the 09:30-15:30 trade size on every day.

Family PS, catalogue idea PS31; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.23 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 632% / 10% / 4% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -1.14 |
| IC t-stat (Newey-West, 10 lags) | -1.71 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -1.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -1.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.66 |
| Sharpe, net, traded one session later | -2.40 |
| Sharpe, net of the cost model ($100M) | -3.35 |
| annual return, net of 5 bps | -4.70% |
| daily turnover | 11.3% |
| cost-model cost a year | 4.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.47% / -1.50% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | -0.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.23 | -0.20 |
| residual Sharpe after momentum and reversal | 0.31 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | -0.21 |
| rank IC x 100 | -0.20 | -0.33 |
| IC t-stat | -1.71 | -2.38 |
| P&L t-stat, gross, unsmoothed | 0.32 | -0.27 |
| Sharpe, gross, best-net half-life | -1.39 | -0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.16 | -1.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.23 | **0.31** | -0.03 | -0.08 | 0.07 |
| unsmoothed (h0) | 0.23 | 0.31 | -0.03 | -0.08 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | 0.14 | 0.42 | 0.11 | 0.13 | 0.21 | 0.10 | 0.17 | 0.08 | -0.12 | -0.16 | -0.39 | -0.50 | -0.38 | 0.17 | 0.47 | -2.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.66 | 0.23 | -10.60% | 10.67% | 84.7% |
| 2 | -4.37 | -0.29 | -6.87% | 6.16% | 48.9% |
| 5 | -3.48 | -0.80 | -5.86% | 4.26% | 33.8% |
| 10 | -2.97 | -1.08 | -5.28% | 3.12% | 24.7% |
| 20 | -2.61 | -1.27 | -4.89% | 2.26% | 17.9% |
| 40 | -2.41 | -1.46 | -4.89% | 1.67% | 13.2% |
| 60 | -2.16 | -1.39 | -4.70% | 1.43% | 11.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.12 | -0.09 | -0.12 | -0.13 | -0.04 | -0.04 | -0.13 | -0.23 | -0.11 | 0.00 | -0.01 | -0.02 | -0.13 | -0.11 | -0.14 | -0.08 | -0.11 | -0.03 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.23 | 0.19 | -7.16 | 0.19 | -7.16 | -1.79 | -2.46 |
| 2023 | -0.16 | 0.27 | -8.26 | 0.27 | -8.26 | -0.86 | -1.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.23

- Top 1% of name-days: 632% of the gross P&L (10% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.31% against 0.32%).
- Against the market: long side 0.54% a year (Sharpe 0.62), short side -0.22% (Sharpe -0.27; positive = its names lagged the market); long share 169%. Raw: long 1.46%, short -1.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -120% | -0.38% | -0.43 | 0.34 |
| mid | 234% | 0.74% | 0.92 | 0.34 |
| high | -13% | -0.04% | -0.05 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CERT@2020-12-11 | CERT | 0.094% | 29.6% | 486 |
| SNTA@2007-02-06 | MDGL | -0.093% | -29.4% | 501 |
| RXDX@2021-03-12 |  | 0.089% | 28.2% | 141 |
| XMTR@2021-06-30 | XMTR | 0.086% | 27.2% | 340 |
| HMST@2012-02-10 | HMST | -0.081% | -25.7% | 461 |
| AVXL@2015-10-28 | AVXL | -0.080% | -25.3% | 501 |
| ACCD@2020-07-02 | ACCD | -0.079% | -25.0% | 501 |
| PRTA@2012-12-21 | PRTA | 0.079% | 24.8% | 501 |
| SILK@2019-04-04 | SILK | -0.077% | -24.4% | 501 |
| APLS@2017-11-09 | APLS | 0.077% | 24.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00110 | 198.9% | -0.2181% | -34.7% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00067 | 268.1% | -0.1784% | -28.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00056 | 259.7% | 0.1450% | 23.1% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00096 | 87.5% | 0.0843% | 13.4% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00085 | 97.0% | -0.0825% | -13.1% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00047 | 165.7% | 0.0783% | 12.5% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00095 | 81.7% | 0.0773% | 12.3% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00112 | 67.7% | 0.0755% | 12.0% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00089 | -80.6% | -0.0717% | -11.4% | yes |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.00084 | 82.5% | 0.0697% | 11.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | 0.13 | -0.49 |

## Trials

Trials in this window, every evaluation counted: **2,122**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
