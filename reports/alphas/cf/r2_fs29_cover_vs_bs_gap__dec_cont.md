# r2_fs29_cover_vs_bs_gap__dec_cont

Decrease leg where the count also fell more than 0.1% inside the quarter (continuing buybacks); 1 / 0 for other filers.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.96 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.03 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 15% / 49% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.39 |
| IC t-stat (Newey-West, 10 lags) | -0.57 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0035 / -0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.72 |
| Sharpe, net, traded one session later | 0.67 |
| Sharpe, net of the cost model ($100M) | 0.53 |
| annual return, net of 5 bps | 1.59% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.62% / 0.54% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 36% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.89 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.48 | 0.56 |
| residual Sharpe after momentum and reversal | 0.96 | 1.11 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.94 |
| rank IC x 100 | -0.23 | 0.40 |
| IC t-stat | -0.57 | 1.28 |
| P&L t-stat, gross, unsmoothed | 0.74 | 0.83 |
| Sharpe, gross, best-net half-life | 0.99 | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.72 | 0.72 |
| best-net half-life | 60 | 60 |
| style R² | 0.50 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.99 | **0.96** | 0.05 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.48 | 0.46 | 0.04 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.12 | -0.33 | -0.06 | -0.11 | -0.03 | 0.13 | -0.05 | -0.00 | 0.15 | 0.26 | 0.48 | 0.57 | 0.44 | -0.12 | 0.50 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.48 | -1.08% | 2.25% | 17.8% |
| 2 | -0.52 | 0.25 | -1.44% | 1.88% | 14.9% |
| 5 | -0.72 | 0.04 | -1.77% | 1.61% | 12.8% |
| 10 | -0.61 | -0.10 | -1.38% | 0.91% | 7.3% |
| 20 | 0.42 | 0.70 | 0.94% | 0.39% | 3.1% |
| 40 | 0.57 | 0.84 | 1.28% | 0.35% | 2.8% |
| 60 | 0.72 | 0.99 | 1.59% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.08 | -0.06 | -0.12 | -0.18 | 0.02 | -0.17 | -0.20 | -0.22 | -0.21 | -0.32 | -0.20 | -0.46 | -0.37 | -0.39 | -0.33 | -0.22 | -0.40 | -0.56 | -0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.92 | 0.77 | 0.52 | 0.16 | -0.62 | 0.77 | 0.52 |
| 2023 | 0.46 | 1.27 | 0.98 | 0.84 | -0.09 | 1.27 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.99

- Top 1% of name-days: -13% of the gross P&L (15% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 2.25% against 2.17%).
- Against the market: long side 1.62% a year (Sharpe 0.56), short side 0.54% (Sharpe 0.32; positive = its names lagged the market); long share 75%. Raw: long 2.52%, short -0.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.20% | 0.16 | 0.33 |
| mid | 21% | 0.45% | 0.33 | 0.32 |
| high | 70% | 1.52% | 1.44 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | -0.289% | -13.3% | 501 |
| CTRA@2018-11-09 | AMR | 0.273% | 12.6% | 456 |
| VST@2017-05-10 | VST | 0.253% | 11.7% | 501 |
| STLD@2004-01-02 | STLD | 0.190% | 8.8% | 501 |
| JBL@2004-01-02 | JBL | 0.169% | 7.8% | 501 |
| EBS@2006-11-15 | EBS | -0.168% | -7.8% | 419 |
| GPOR@2021-05-18 | GPOR | 0.167% | 7.7% | 376 |
| BLDR@2005-06-22 | BLDR | 0.162% | 7.5% | 501 |
| AMPH@2014-06-25 | AMPH | 0.162% | 7.4% | 397 |
| ENVAw@2014-10-30 | ENVA | 0.149% | 6.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-10-28 | DVA@2004-01-02 | DVA | 0.00614 | -27.1% | -0.1664% | -3.9% |  |
| 2023-01-20 | ALLY@2014-04-10 | ALLY | 0.00669 | 20.0% | 0.1339% | 3.1% |  |
| 2023-09-26 | UNFI@2004-01-02 | UNFI | 0.00442 | -27.4% | -0.1213% | -2.8% |  |
| 2023-09-28 | JBL@2004-01-02 | JBL | 0.00645 | 18.8% | 0.1212% | 2.8% |  |
| 2022-04-22 | HCA@2011-03-10 | HCA | 0.00554 | -21.8% | -0.1209% | -2.8% |  |
| 2022-05-18 | TGT@2004-01-02 | TGT | 0.00469 | -24.9% | -0.1170% | -2.7% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | 0.00183 | -56.9% | -0.1039% | -2.4% |  |
| 2023-08-11 | FWRD@2004-01-02 | FWRD | 0.00409 | -25.4% | -0.1036% | -2.4% |  |
| 2022-02-25 | AGO@2004-04-23 | AGO | 0.00768 | 13.2% | 0.1017% | 2.4% |  |
| 2022-08-04 | TTMI@2004-01-02 | TTMI | 0.00453 | 22.4% | 0.1012% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 78% of the gross P&L (24% of the absolute contributions); top 10 names: 66%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.52% against 1.41%).
- Against the market: long side 1.75% a year (Sharpe 0.47), short side -0.35% (Sharpe -0.14; positive = its names lagged the market); long share 125%. Raw: long 2.68%, short -1.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -40% | -0.56% | -0.31 | 0.31 |
| mid | 83% | 1.17% | 0.57 | 0.32 |
| high | 57% | 0.80% | 0.46 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | -1.045% | -73.9% | 328 |
| PLCE@2004-01-02 | PLCE | 0.782% | 55.3% | 338 |
| CBRL@2004-01-02 | CBRL | 0.601% | 42.5% | 330 |
| JBL@2004-01-02 | JBL | 0.574% | 40.6% | 336 |
| HRIw@2016-06-20 | HRI | 0.550% | 38.9% | 336 |
| LOW@2004-01-02 | LOW | -0.515% | -36.4% | 330 |
| CIEN@2004-01-02 | CIEN | -0.505% | -35.7% | 336 |
| ADBE@2004-01-02 | ADBE | 0.455% | 32.1% | 336 |
| GMS@2016-05-26 | GMS | 0.422% | 29.8% | 331 |
| PLAY@2014-10-10 | PLAY | -0.390% | -27.6% | 329 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-10-18 | MLHR@2004-01-02 | MLKN | 0.09707 | -6.6% | -0.6404% | -22.8% |  |
| 2022-10-13 | VSCO@2021-08-03 | VSCO | 0.05621 | 10.2% | 0.5725% | 20.4% |  |
| 2023-01-20 | PLCE@2004-01-02 | PLCE | 0.05669 | 9.0% | 0.5096% | 18.1% |  |
| 2023-10-18 | CIEN@2004-01-02 | CIEN | 0.14108 | -3.4% | -0.4756% | -16.9% |  |
| 2023-01-27 | PLCE@2004-01-02 | PLCE | 0.06538 | 7.2% | 0.4693% | 16.7% |  |
| 2023-10-23 | ASO@2020-10-02 | ASO | 0.09561 | -4.8% | -0.4635% | -16.5% |  |
| 2022-01-26 | CTRN@2005-05-18 | CTRN | 0.04469 | -9.8% | -0.4398% | -15.6% |  |
| 2022-01-24 | PLCE@2004-01-02 | PLCE | 0.04416 | 9.7% | 0.4304% | 15.3% |  |
| 2022-01-24 | ZUMZ@2005-05-06 | ZUMZ | 0.04292 | 10.0% | 0.4278% | 15.2% |  |
| 2022-01-20 | CTRN@2005-05-18 | CTRN | 0.04214 | -10.0% | -0.4223% | -15.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.49 | -0.14 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **638**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
