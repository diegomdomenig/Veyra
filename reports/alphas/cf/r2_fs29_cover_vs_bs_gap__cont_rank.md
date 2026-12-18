# r2_fs29_cover_vs_bs_gap__cont_rank

__dec_cont ranked by the post-quarter fall -X (0 for other filers).

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.96 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.03 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 15% / 51% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.46 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0019 / -0.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.73 |
| Sharpe, net, traded one session later | 0.67 |
| Sharpe, net of the cost model ($100M) | 0.53 |
| annual return, net of 5 bps | 1.61% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.64% / 0.53% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 36% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.89 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.47 | 0.54 |
| residual Sharpe after momentum and reversal | 0.96 | 1.10 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.95 |
| rank IC x 100 | -0.19 | 0.40 |
| IC t-stat | -0.46 | 1.26 |
| P&L t-stat, gross, unsmoothed | 0.72 | 0.80 |
| Sharpe, gross, best-net half-life | 0.99 | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.73 | 0.72 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.99 | **0.96** | 0.05 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.47 | 0.45 | 0.04 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.12 | -0.33 | -0.06 | -0.11 | -0.02 | 0.13 | -0.05 | -0.00 | 0.15 | 0.25 | 0.48 | 0.57 | 0.44 | -0.12 | 0.51 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.47 | -1.10% | 2.25% | 17.8% |
| 2 | -0.52 | 0.25 | -1.44% | 1.88% | 14.9% |
| 5 | -0.70 | 0.06 | -1.73% | 1.61% | 12.8% |
| 10 | -0.60 | -0.09 | -1.37% | 0.92% | 7.3% |
| 20 | 0.43 | 0.71 | 0.98% | 0.39% | 3.1% |
| 40 | 0.58 | 0.84 | 1.31% | 0.35% | 2.8% |
| 60 | 0.73 | 0.99 | 1.61% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.04 | -0.01 | -0.08 | -0.14 | 0.06 | -0.11 | -0.16 | -0.16 | -0.15 | -0.27 | -0.15 | -0.41 | -0.32 | -0.34 | -0.28 | -0.17 | -0.37 | -0.53 | -0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.89 | 0.72 | 0.47 | 0.10 | -0.68 | 0.72 | 0.47 |
| 2023 | 0.52 | 1.33 | 1.05 | 0.89 | -0.04 | 1.33 | 1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.99

- Top 1% of name-days: -13% of the gross P&L (15% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 2.27% against 2.19%).
- Against the market: long side 1.64% a year (Sharpe 0.57), short side 0.53% (Sharpe 0.31; positive = its names lagged the market); long share 76%. Raw: long 2.55%, short -0.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.21% | 0.16 | 0.33 |
| mid | 21% | 0.47% | 0.34 | 0.32 |
| high | 69% | 1.51% | 1.43 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRA@2018-11-09 | AMR | 0.292% | 13.3% | 456 |
| CTRN@2005-05-18 | CTRN | -0.288% | -13.1% | 501 |
| VST@2017-05-10 | VST | 0.268% | 12.2% | 501 |
| STLD@2004-01-02 | STLD | 0.190% | 8.7% | 501 |
| JBL@2004-01-02 | JBL | 0.171% | 7.8% | 501 |
| GPOR@2021-05-18 | GPOR | 0.169% | 7.7% | 376 |
| BLDR@2005-06-22 | BLDR | 0.169% | 7.7% | 501 |
| EBS@2006-11-15 | EBS | -0.164% | -7.5% | 419 |
| AMPH@2014-06-25 | AMPH | 0.155% | 7.1% | 397 |
| ENVAw@2014-10-30 | ENVA | 0.148% | 6.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-10-28 | DVA@2004-01-02 | DVA | 0.00628 | -27.1% | -0.1701% | -3.9% |  |
| 2023-01-20 | ALLY@2014-04-10 | ALLY | 0.00681 | 20.0% | 0.1363% | 3.1% |  |
| 2022-04-22 | HCA@2011-03-10 | HCA | 0.00554 | -21.8% | -0.1208% | -2.8% |  |
| 2023-09-26 | UNFI@2004-01-02 | UNFI | 0.00437 | -27.4% | -0.1198% | -2.8% |  |
| 2023-09-28 | JBL@2004-01-02 | JBL | 0.00632 | 18.8% | 0.1187% | 2.7% |  |
| 2022-05-18 | TGT@2004-01-02 | TGT | 0.00476 | -24.9% | -0.1187% | -2.7% |  |
| 2022-02-25 | AGO@2004-04-23 | AGO | 0.00811 | 13.2% | 0.1073% | 2.5% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | 0.00182 | -56.9% | -0.1034% | -2.4% |  |
| 2023-10-25 | GBX@2004-01-02 | GBX | 0.00574 | -17.9% | -0.1026% | -2.4% |  |
| 2022-11-10 | ALLY@2014-04-10 | ALLY | 0.00662 | 15.5% | 0.1023% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: 73% of the gross P&L (24% of the absolute contributions); top 10 names: 122%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.51% against 1.40%).
- Against the market: long side 1.70% a year (Sharpe 0.45), short side -0.31% (Sharpe -0.12; positive = its names lagged the market); long share 122%. Raw: long 2.62%, short -1.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -48% | -0.67% | -0.36 | 0.32 |
| mid | 90% | 1.26% | 0.60 | 0.32 |
| high | 58% | 0.81% | 0.46 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | -1.099% | -78.7% | 328 |
| PLCE@2004-01-02 | PLCE | 0.854% | 61.2% | 338 |
| CBRL@2004-01-02 | CBRL | 0.600% | 43.0% | 330 |
| JBL@2004-01-02 | JBL | 0.597% | 42.8% | 336 |
| HRIw@2016-06-20 | HRI | 0.541% | 38.7% | 336 |
| LOW@2004-01-02 | LOW | -0.529% | -37.8% | 330 |
| CIEN@2004-01-02 | CIEN | -0.499% | -35.7% | 336 |
| ADBE@2004-01-02 | ADBE | 0.447% | 32.0% | 336 |
| GMS@2016-05-26 | GMS | 0.400% | 28.7% | 331 |
| ENVAw@2014-10-30 | ENVA | 0.390% | 27.9% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-10-18 | MLHR@2004-01-02 | MLKN | 0.09948 | -6.6% | -0.6563% | -23.6% |  |
| 2022-10-13 | VSCO@2021-08-03 | VSCO | 0.05957 | 10.2% | 0.6067% | 21.8% |  |
| 2023-01-20 | PLCE@2004-01-02 | PLCE | 0.06048 | 9.0% | 0.5437% | 19.6% |  |
| 2023-01-27 | PLCE@2004-01-02 | PLCE | 0.07044 | 7.2% | 0.5057% | 18.2% |  |
| 2023-10-18 | CIEN@2004-01-02 | CIEN | 0.13982 | -3.4% | -0.4714% | -17.0% |  |
| 2022-01-24 | ZUMZ@2005-05-06 | ZUMZ | 0.04684 | 10.0% | 0.4669% | 16.8% |  |
| 2022-01-26 | CTRN@2005-05-18 | CTRN | 0.04658 | -9.8% | -0.4583% | -16.5% |  |
| 2023-10-23 | ASO@2020-10-02 | ASO | 0.09293 | -4.8% | -0.4505% | -16.2% |  |
| 2022-01-20 | CTRN@2005-05-18 | CTRN | 0.04350 | -10.0% | -0.4359% | -15.7% |  |
| 2023-01-23 | SIG@2004-11-16 | SIG | 0.05458 | 7.8% | 0.4231% | 15.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.45 | -0.09 | -0.23 |

## Trials

Trials in this window, every evaluation counted: **2,990**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
