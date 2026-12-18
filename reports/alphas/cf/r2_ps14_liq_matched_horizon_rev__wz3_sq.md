# r2_ps14_liq_matched_horizon_rev__wz3_sq

-Z_3 to t-1 times slow**2 (no gate).

Family PS, catalogue idea PS14; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.69** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.60 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.71 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 107% / 12% / -13% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.19 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 11.9% |
| cost-model cost a year | 3.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.58% / 1.28% |
| beta to the equal-weighted market | 0.09 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 1.26 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.04 | 1.26 |
| residual Sharpe after momentum and reversal | 1.60 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 1.24 |
| rank IC x 100 | -0.06 | 0.53 |
| IC t-stat | -0.19 | 1.25 |
| P&L t-stat, gross, unsmoothed | -0.05 | 1.99 |
| Sharpe, gross, best-net half-life | 0.69 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.75 | 0.88 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.69 | **1.60** | -0.61 | 0.34 | 0.75 |
| unsmoothed (h0) | -0.04 | -0.35 | 0.04 | 0.56 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.50 | 0.44 | -0.04 | -0.01 | 0.00 | 0.40 | -0.73 | -0.34 | 0.01 | -0.46 | 0.07 | 0.05 | -0.07 | 0.01 | -0.01 | 0.75 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.44 | -0.04 | -9.47% | 9.12% | 72.4% |
| 2 | -1.80 | 0.04 | -6.01% | 5.89% | 46.8% |
| 5 | -1.13 | 0.11 | -4.06% | 4.21% | 33.4% |
| 10 | -0.63 | 0.28 | -2.35% | 3.14% | 24.9% |
| 20 | -0.17 | 0.50 | -0.64% | 2.33% | 18.5% |
| 40 | 0.14 | 0.63 | 0.56% | 1.75% | 13.9% |
| 60 | 0.27 | 0.69 | 1.11% | 1.50% | 11.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.20 | -0.25 | 0.10 | 0.00 | -0.20 | -0.39 | -0.26 | -0.02 | -0.07 | -0.22 | -0.15 | 0.05 | 0.32 | 0.28 | -0.01 | -0.46 | -0.23 | 0.30 | 0.65 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.23 | 0.45 | 0.08 | -0.67 | -3.68 | 0.45 | 0.08 |
| 2023 | 0.11 | 1.05 | 0.54 | 0.82 | -3.20 | 1.05 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.69

- Top 1% of name-days: 107% of the gross P&L (12% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.92% against 2.86%).
- Against the market: long side 1.58% a year (Sharpe 0.89), short side 1.28% (Sharpe 0.46; positive = its names lagged the market); long share 55%. Raw: long 2.48%, short 0.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.39% | 0.27 | 0.35 |
| mid | 67% | 1.92% | 1.22 | 0.32 |
| high | 19% | 0.55% | 0.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | -0.156% | -5.5% | 333 |
| CVNA@2017-04-28 | CVNA | -0.109% | -3.8% | 481 |
| RXDX@2021-03-12 |  | 0.099% | 3.5% | 187 |
| CRTX@2019-05-09 | CRTX | 0.089% | 3.1% | 39 |
| SKYW@2004-01-02 | SKYW | -0.084% | -2.9% | 501 |
| LOB@2015-07-23 | LOB | -0.081% | -2.9% | 500 |
| PRVB@2018-07-24 |  | 0.081% | 2.8% | 81 |
| MHO@2004-01-02 | MHO | -0.075% | -2.6% | 501 |
| EVA@2015-04-29 | EVA | -0.071% | -2.5% | 378 |
| NNOX@2020-08-21 | NNOX | -0.071% | -2.5% | 125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00103 | 165.7% | 0.1706% | 3.0% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00065 | 259.7% | 0.1682% | 3.0% |  |
| 2022-06-06 | MOTV@2021-02-01 | FRGE | -0.00506 | -25.8% | 0.1305% | 2.3% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00164 | -67.2% | -0.1102% | -1.9% |  |
| 2022-05-03 | HRMY@2020-08-19 | HRMY | 0.00568 | -17.6% | -0.0998% | -1.8% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00113 | 82.0% | 0.0929% | 1.6% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00132 | 69.3% | -0.0918% | -1.6% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | 0.00159 | -56.7% | -0.0899% | -1.6% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00045 | 198.9% | -0.0899% | -1.6% |  |
| 2022-05-12 | APP@2021-04-15 | APP | 0.00254 | 34.7% | 0.0880% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: -349% of the gross P&L (9% of the absolute contributions); top 10 names: -242%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.23% against -0.10%).
- Against the market: long side 0.95% a year (Sharpe 0.51), short side -1.05% (Sharpe -0.45; positive = its names lagged the market); long share -924%. Raw: long 1.88%, short -1.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 519% | -0.54% | -0.49 | 0.36 |
| mid | -539% | 0.56% | 0.46 | 0.32 |
| high | 120% | -0.13% | -0.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVCR@2015-10-02 | NVCR | 0.072% | -68.8% | 501 |
| WYNN@2004-01-02 | WYNN | 0.061% | -58.4% | 501 |
| PRO@2007-06-28 | PRO | 0.060% | -57.4% | 501 |
| KRTX@2019-06-28 | KRTX | 0.059% | -56.4% | 480 |
| CADE@2017-04-13 | CADE | 0.057% | -54.9% | 501 |
| MARA@2014-07-28 | MARA | -0.057% | 54.7% | 481 |
| ARGN@2004-01-02 | THRM | 0.055% | -53.1% | 501 |
| DIOD@2004-01-02 | DIOD | -0.055% | 52.7% | 501 |
| LVS@2004-12-15 | LVS | 0.054% | -52.2% | 501 |
| LMND@2020-07-02 | LMND | -0.054% | 52.0% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00115 | 67.7% | 0.0778% | -37.5% |  |
| 2022-11-08 | RCM@2017-03-15 | RCM | 0.00130 | -49.8% | -0.0647% | 31.2% |  |
| 2022-08-23 | INDO@2019-12-19 | INDO | -0.00127 | 49.4% | -0.0628% | 30.2% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00045 | 135.8% | -0.0607% | 29.2% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00065 | 92.9% | 0.0606% | -29.2% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | -0.00098 | -56.9% | 0.0557% | -26.8% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | 0.00113 | -47.1% | -0.0531% | 25.6% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00103 | 49.9% | 0.0516% | -24.9% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00073 | 68.5% | 0.0501% | -24.1% |  |
| 2023-10-23 | TGH@2007-10-10 | TGH | 0.00103 | 44.7% | 0.0459% | -22.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | -0.12 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **708**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
