# r2_ps45_rule201_trigger_daily__1530_ts

Short the triggered names from the trigger (day t by 15:30, the restricted day ahead) through the first unrestricted day (age 1, not triggered again).

Family PS, catalogue idea PS45; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.85** |
| Sharpe, gross, unsmoothed | 1.85 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.89 / 1.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.99 / 1.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 101% / 49% / 16% |
| rank IC (1 session ahead), mean | -0.0132 |
| IC information ratio, annualised | -1.11 |
| IC t-stat (Newey-West, 10 lags) | -1.74 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0113 / -0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.62 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.61 |
| Sharpe, net, traded one session later | 0.93 |
| Sharpe, net of the cost model ($100M) | 0.54 |
| annual return, net of 5 bps | 6.74% |
| daily turnover | 7.7% |
| cost-model cost a year | 4.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.68% / 8.64% |
| beta to the equal-weighted market | -0.09 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.50.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.85 | 1.49 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.85 | 1.49 |
| residual Sharpe after momentum and reversal | 1.89 | 1.82 |
| Sharpe, gross, returns clipped at ±30% | 1.99 | 1.56 |
| rank IC x 100 | -1.32 | -0.61 |
| IC t-stat | -1.74 | -1.51 |
| P&L t-stat, gross, unsmoothed | 2.62 | 2.13 |
| Sharpe, gross, best-net half-life | 1.46 | 1.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.24 | 0.67 |
| best-net half-life | 40 | 0 |
| style R² | 0.52 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.85 | **1.89** | 0.09 | -0.30 | 0.02 |
| unsmoothed (h0) | 1.85 | 1.89 | 0.09 | -0.30 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.39 | -0.50 | -0.38 | -0.06 | 0.02 | -0.43 | 0.35 | 0.19 | -0.11 | 0.33 | 0.01 | 0.11 | 0.49 | 0.17 | -0.12 | 0.52 | 1.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.61 | 1.85 | 5.40% | 10.79% | 85.6% |
| 2 | 0.58 | 1.36 | 3.37% | 4.28% | 33.9% |
| 5 | 0.76 | 1.29 | 3.83% | 2.45% | 19.5% |
| 10 | 0.98 | 1.36 | 4.81% | 1.65% | 13.1% |
| 20 | 1.12 | 1.40 | 5.68% | 1.20% | 9.6% |
| 40 | 1.24 | 1.46 | 6.74% | 0.97% | 7.7% |
| 60 | 1.13 | 1.33 | 6.36% | 0.89% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.32 | -0.67 | -1.02 | -0.81 | -1.24 | -0.89 | -1.11 | -1.17 | -1.32 | -1.27 | -1.05 | -0.96 | -1.01 | -0.57 | -0.25 | -0.90 | -1.21 | -1.41 | -1.57 | -1.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -2.17 | 2.42 | 1.04 | 2.42 | 1.04 | 1.77 | 1.54 |
| 2023 | -0.45 | 1.39 | 0.25 | 1.39 | 0.25 | 1.14 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.85

- Top 1% of name-days: 101% of the gross P&L (49% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 1.99 (return a year 16.44% against 16.44%).
- Against the market: long side -2.41% a year (Sharpe -0.48), short side 18.85% (Sharpe 1.69; positive = its names lagged the market); long share -15%. Raw: long -1.57%, short 18.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 7.40% | 1.31 | 0.36 |
| mid | 15% | 2.47% | 0.49 | 0.34 |
| high | 40% | 6.57% | 1.35 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PSAC@2020-09-02 | FFIE | 1.993% | 12.1% | 20 |
| RETA@2016-05-26 |  | -1.900% | -11.6% | 431 |
| GME@2004-01-02 | GME | -1.535% | -9.3% | 495 |
| AMBC@2013-05-01 | AMBC | 1.478% | 9.0% | 496 |
| FRC@2010-12-09 |  | 1.422% | 8.6% | 326 |
| SI@2019-11-07 | SI | 1.235% | 7.5% | 312 |
| BTAI@2018-03-08 | BTAI | -0.993% | -6.0% | 415 |
| INDO@2019-12-19 | INDO | 0.950% | 5.8% | 169 |
| TGTX@2013-05-30 | TGTX | -0.913% | -5.6% | 411 |
| APLS@2017-11-09 | APLS | 0.866% | 5.3% | 496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.01604 | 198.9% | -3.1908% | -9.8% |  |
| 2022-03-18 | AMBC@2013-05-01 | AMBC | -0.11687 | -22.5% | 2.6301% | 8.0% |  |
| 2023-09-27 | PSAC@2020-09-02 | FFIE | -0.03627 | -44.3% | 1.6072% | 4.9% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.02657 | 57.7% | -1.5322% | -4.7% |  |
| 2023-03-09 | SI@2019-11-07 | SI | -0.03334 | -42.2% | 1.4054% | 4.3% |  |
| 2023-12-29 | MARA@2014-07-28 | MARA | -0.08116 | -16.4% | 1.3339% | 4.1% |  |
| 2023-07-03 | BTAI@2018-03-08 | BTAI | -0.06961 | 18.3% | -1.2751% | -3.9% |  |
| 2023-09-25 | MORF@2019-06-27 | MORF | -0.03442 | -36.9% | 1.2705% | 3.9% |  |
| 2022-03-22 | GME@2004-01-02 | GME | -0.03815 | 30.7% | -1.1719% | -3.6% |  |
| 2022-01-21 | PTON@2019-09-26 | PTON | -0.09856 | 11.7% | -1.1557% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.77 | -1.04 | -0.75 |

## Trials

Trials in this window, every evaluation counted: **3,662**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
