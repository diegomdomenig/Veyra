# r2_fs29_cover_vs_bs_gap__dec

Decrease leg: -X where X < -0.3% (falling count), 0 for other filers in the 42-session hold (long the falling counts against the other filers).

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.80 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.84 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 14% / 32% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.07 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | -0.0015 / -0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.53 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.30 |
| annual return, net of 5 bps | 1.10% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / 0.54% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 36% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.77 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.56 | 0.61 |
| residual Sharpe after momentum and reversal | 0.80 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.82 |
| rank IC x 100 | 0.02 | 0.62 |
| IC t-stat | 0.07 | 2.06 |
| P&L t-stat, gross, unsmoothed | 0.91 | 0.96 |
| Sharpe, gross, best-net half-life | 0.82 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.59 |
| best-net half-life | 60 | 60 |
| style R² | 0.48 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.82 | **0.80** | 0.04 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.56 | 0.54 | 0.03 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.10 | -0.34 | -0.05 | -0.13 | -0.02 | 0.11 | -0.04 | 0.03 | 0.11 | 0.27 | 0.45 | 0.56 | 0.40 | -0.12 | 0.48 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.56 | -0.85% | 2.23% | 17.7% |
| 2 | -0.22 | 0.56 | -0.61% | 1.88% | 14.9% |
| 5 | -0.34 | 0.40 | -0.85% | 1.59% | 12.6% |
| 10 | -0.50 | 0.02 | -1.11% | 0.91% | 7.2% |
| 20 | 0.40 | 0.70 | 0.86% | 0.40% | 3.2% |
| 40 | 0.48 | 0.77 | 1.03% | 0.36% | 2.9% |
| 60 | 0.53 | 0.82 | 1.10% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.12 | 0.18 | 0.03 | 0.06 | 0.16 | 0.08 | 0.03 | -0.07 | -0.12 | -0.06 | -0.06 | -0.35 | -0.28 | -0.23 | -0.19 | -0.14 | -0.32 | -0.55 | -0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.53 | 0.10 | -0.18 | 0.16 | -0.59 | 0.10 | -0.18 |
| 2023 | 0.58 | 1.68 | 1.37 | 1.05 | 0.07 | 1.68 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.82

- Top 1% of name-days: 15% of the gross P&L (14% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.73% against 1.70%).
- Against the market: long side 1.14% a year (Sharpe 0.44), short side 0.54% (Sharpe 0.38; positive = its names lagged the market); long share 68%. Raw: long 2.05%, short -0.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.03% | 0.03 | 0.34 |
| mid | 46% | 0.78% | 0.65 | 0.31 |
| high | 52% | 0.88% | 0.81 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | -0.272% | -16.0% | 501 |
| TSE@2014-06-12 | TSE | -0.227% | -13.3% | 501 |
| CTRA@2018-11-09 | AMR | 0.221% | 13.0% | 456 |
| VST@2017-05-10 | VST | 0.203% | 12.0% | 501 |
| JBL@2004-01-02 | JBL | 0.176% | 10.4% | 501 |
| BLDR@2005-06-22 | BLDR | 0.169% | 9.9% | 501 |
| BBBY@2004-01-02 | BBBY | -0.154% | -9.1% | 113 |
| ATKR@2016-06-10 | ATKR | 0.148% | 8.7% | 501 |
| GPOR@2021-05-18 | GPOR | 0.138% | 8.1% | 376 |
| APPY@2007-08-28 | RIOT | 0.133% | 7.8% | 226 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-12-18 | LNTH@2015-06-25 | LNTH | 0.00599 | -26.9% | -0.1610% | -4.8% |  |
| 2022-02-24 | PANL@2004-01-02 | OLED | 0.00685 | 22.7% | 0.1556% | 4.6% |  |
| 2022-10-28 | DVA@2004-01-02 | DVA | 0.00502 | -27.1% | -0.1359% | -4.0% |  |
| 2022-08-19 | BBBY@2004-01-02 | BBBY | 0.00310 | -40.5% | -0.1257% | -3.7% |  |
| 2022-08-08 | BBBY@2004-01-02 | BBBY | 0.00305 | 39.8% | 0.1216% | 3.6% |  |
| 2022-11-10 | TGTX@2013-05-30 | TGTX | 0.00177 | 63.4% | 0.1120% | 3.3% |  |
| 2023-01-20 | ALLY@2014-04-10 | ALLY | 0.00546 | 20.0% | 0.1093% | 3.2% |  |
| 2023-09-28 | JBL@2004-01-02 | JBL | 0.00566 | 18.8% | 0.1063% | 3.1% |  |
| 2022-08-05 | BBBY@2004-01-02 | BBBY | 0.00306 | 32.7% | 0.0999% | 3.0% |  |
| 2023-10-25 | ATEC@2006-06-02 | ATEC | 0.00453 | -21.2% | -0.0962% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: 142% of the gross P&L (22% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.60% against 1.63%).
- Against the market: long side 1.41% a year (Sharpe 0.40), short side 0.18% (Sharpe 0.08; positive = its names lagged the market); long share 88%. Raw: long 2.35%, short -0.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -37% | -0.60% | -0.35 | 0.33 |
| mid | 107% | 1.74% | 0.95 | 0.31 |
| high | 30% | 0.49% | 0.28 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | -0.844% | -51.8% | 328 |
| PLCE@2004-01-02 | PLCE | 0.656% | 40.2% | 338 |
| CBRL@2004-01-02 | CBRL | 0.544% | 33.4% | 330 |
| CIEN@2004-01-02 | CIEN | -0.477% | -29.3% | 336 |
| LOW@2004-01-02 | LOW | -0.476% | -29.2% | 330 |
| HRIw@2016-06-20 | HRI | 0.456% | 28.0% | 336 |
| ADBE@2004-01-02 | ADBE | 0.405% | 24.9% | 336 |
| VSCO@2021-08-03 | VSCO | 0.400% | 24.5% | 232 |
| ALNY@2004-05-28 | ALNY | 0.347% | 21.3% | 332 |
| GMS@2016-05-26 | GMS | 0.347% | 21.3% | 331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-03 | ALNY@2004-05-28 | ALNY | 0.01369 | 49.3% | 0.6753% | 20.8% |  |
| 2023-10-18 | MLHR@2004-01-02 | MLKN | 0.09948 | -6.6% | -0.6563% | -20.3% |  |
| 2022-10-13 | VSCO@2021-08-03 | VSCO | 0.05744 | 10.2% | 0.5850% | 18.1% |  |
| 2023-10-18 | CIEN@2004-01-02 | CIEN | 0.13982 | -3.4% | -0.4714% | -14.6% |  |
| 2023-01-27 | PLCE@2004-01-02 | PLCE | 0.06460 | 7.2% | 0.4637% | 14.3% |  |
| 2023-10-23 | ASO@2020-10-02 | ASO | 0.09293 | -4.8% | -0.4505% | -13.9% |  |
| 2023-01-20 | PLCE@2004-01-02 | PLCE | 0.04734 | 9.0% | 0.4255% | 13.1% |  |
| 2022-01-26 | CTRN@2005-05-18 | CTRN | 0.04095 | -9.8% | -0.4030% | -12.4% |  |
| 2023-10-16 | CIEN@2004-01-02 | CIEN | 0.11166 | 3.6% | 0.4015% | 12.4% |  |
| 2023-07-26 | VSCO@2021-08-03 | VSCO | 0.05743 | 7.0% | 0.4014% | 12.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.53 | 0.21 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **652**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
