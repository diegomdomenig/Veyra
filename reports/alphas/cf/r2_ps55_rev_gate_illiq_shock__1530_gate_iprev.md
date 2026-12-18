# r2_ps55_rev_gate_illiq_shock__1530_gate_iprev

Z_3 ending at 15:30 times the close-panel gate I (bars to t-1 only): which input carries the 15:30 gain.

Family PS, catalogue idea PS55; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.07** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.07 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.32 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 13% / 472% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 0.50 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.27 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.16 |
| Sharpe, net, traded one session later | -1.09 |
| Sharpe, net of the cost model ($100M) | -2.92 |
| annual return, net of 5 bps | -1.98% |
| daily turnover | 14.7% |
| cost-model cost a year | 4.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.42% / 0.59% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | 0.35 |
| best-gross half-life | 40 | 2 |
| Sharpe, gross, unsmoothed | -0.20 | 0.34 |
| residual Sharpe after momentum and reversal | 0.07 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | -0.32 | 0.24 |
| rank IC x 100 | 0.06 | 0.13 |
| IC t-stat | 0.50 | 1.09 |
| P&L t-stat, gross, unsmoothed | -0.27 | 0.47 |
| Sharpe, gross, best-net half-life | 0.07 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.16 | -0.95 |
| best-net half-life | 40 | 40 |
| style R² | 0.18 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.07 | **0.07** | 0.04 | -0.06 | 0.03 |
| unsmoothed (h0) | -0.20 | -0.18 | -0.00 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.03 | 0.14 | 0.01 | 0.14 | 0.03 | 0.10 | 0.11 | -0.04 | -0.05 | -0.12 | -0.30 | -0.24 | -0.30 | 0.05 | 0.18 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.28 | -0.20 | -11.73% | 11.23% | 89.1% |
| 2 | -5.15 | -0.13 | -7.13% | 6.69% | 53.1% |
| 5 | -3.82 | -0.43 | -5.46% | 4.59% | 36.5% |
| 10 | -3.01 | -0.54 | -4.41% | 3.37% | 26.8% |
| 20 | -2.05 | -0.29 | -3.18% | 2.47% | 19.6% |
| 40 | -1.16 | 0.07 | -1.98% | 1.85% | 14.7% |
| 60 | -1.22 | -0.06 | -1.93% | 1.59% | 12.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.04 | 0.15 | 0.01 | -0.06 | -0.07 | 0.00 | -0.04 | -0.02 | -0.02 | -0.03 | -0.04 | -0.06 | -0.09 | -0.14 | -0.14 | -0.05 | -0.09 | 0.08 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.01 | -0.89 | -2.10 | 0.17 | -8.68 | -0.89 | -2.10 |
| 2023 | 0.10 | 1.09 | -0.17 | -0.58 | -9.90 | 1.09 | -0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.07

- Top 1% of name-days: 55% of the gross P&L (13% of the absolute contributions); top 10 names: 472%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -0.47% against 0.12%).
- Against the market: long side -0.42% a year (Sharpe -0.32), short side 0.59% (Sharpe 0.69; positive = its names lagged the market); long share -244%. Raw: long 0.45%, short -0.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 464% | 0.57% | 0.47 | 0.33 |
| mid | 28% | 0.03% | 0.03 | 0.34 |
| high | -392% | -0.48% | -0.46 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.562% | 455.2% | 210 |
| COIN@2021-04-14 | COIN | -0.182% | -147.6% | 438 |
| HYFM@2020-12-10 | HYFM | -0.172% | -139.0% | 125 |
| RXDX@2021-03-12 |  | 0.131% | 105.9% | 187 |
| PRVB@2018-07-24 |  | 0.127% | 103.0% | 81 |
| SKYW@2004-01-02 | SKYW | 0.120% | 97.4% | 501 |
| PSAC@2020-09-02 | FFIE | 0.112% | 90.5% | 20 |
| CHPT@2021-03-01 | CHPT | -0.108% | -87.4% | 399 |
| CYTK@2004-04-29 | CYTK | -0.101% | -81.7% | 501 |
| YEXT@2017-04-13 | YEXT | 0.094% | 76.2% | 207 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00732 | 135.8% | 0.9938% | 404.9% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00088 | 259.7% | 0.2298% | 93.6% |  |
| 2023-09-07 | YEXT@2017-04-13 | YEXT | -0.00669 | -27.9% | 0.1864% | 75.9% |  |
| 2023-09-13 | PSAC@2020-09-02 | FFIE | -0.00495 | 32.0% | -0.1581% | -64.4% |  |
| 2023-11-14 | IMMY@2013-02-08 | HROW | 0.00407 | -36.0% | -0.1466% | -59.7% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00086 | 165.7% | 0.1420% | 57.8% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00103 | 124.8% | -0.1282% | -52.2% |  |
| 2023-11-09 | CDLX@2018-02-09 | CDLX | -0.00225 | -54.4% | 0.1226% | 49.9% |  |
| 2022-05-12 | APP@2021-04-15 | APP | 0.00343 | 34.7% | 0.1191% | 48.5% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00089 | 118.4% | 0.1057% | 43.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: 281% of the gross P&L (10% of the absolute contributions); top 10 names: -105%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.30% against -0.25%).
- Against the market: long side 0.40% a year (Sharpe 0.53), short side -0.65% (Sharpe -0.85; positive = its names lagged the market); long share -160%. Raw: long 1.33%, short -1.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | -0.13% | -0.16 | 0.33 |
| mid | -44% | 0.11% | 0.15 | 0.34 |
| high | 90% | -0.22% | -0.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACCD@2020-07-02 | ACCD | -0.122% | 49.2% | 501 |
| PTON@2019-09-26 | PTON | -0.108% | 43.6% | 480 |
| OSH@2020-08-06 |  | 0.099% | -39.7% | 334 |
| ADPT@2019-06-27 | ADPT | 0.096% | -38.7% | 461 |
| CENX@2004-01-02 | CENX | 0.079% | -31.6% | 480 |
| PACB@2010-10-27 | PACB | 0.078% | -31.2% | 458 |
| FRC@2010-12-09 |  | 0.072% | -29.0% | 333 |
| COIN@2021-04-14 | COIN | -0.071% | 28.8% | 438 |
| AMC@2013-12-18 | AMC | 0.071% | -28.4% | 417 |
| TRWH@2019-03-29 | BALY | 0.068% | -27.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00052 | 259.7% | 0.1348% | -27.3% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00098 | 135.8% | 0.1335% | -27.0% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00100 | 87.5% | 0.0876% | -17.7% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00102 | 81.7% | -0.0836% | 16.9% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00065 | 124.8% | -0.0812% | 16.4% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00063 | 118.4% | 0.0748% | -15.2% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | -0.00107 | 66.3% | -0.0707% | 14.3% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00090 | -74.6% | 0.0669% | -13.5% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00023 | 268.1% | -0.0610% | 12.4% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00054 | 109.2% | 0.0592% | -12.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.18 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **4,278**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
