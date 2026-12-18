# r2_fs78_opinc_reclass_shift

Sum over the last 252 sessions of comparative-column recasts of a prior period's operating income with revenue and net income unchanged (|dRev| < 0.5%, |dNI| < 0.1% of first-reported revenue): -ro for upward recasts (ro = (restated - first-reported op_income) / |first-reported revenue| > 0.2%), +0.25|ro| for downward ones; ASU 2017-07 / ASC 606 adoption year masked; clipped +-0.05; known at filed + 1; other names 0; sessions with under 10 event names NaN.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.40** |
| Sharpe, gross, unsmoothed | -0.41 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.39 / -0.40 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.21 / -0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 169% / 60% / 112% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 0.60 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0140 / -1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.53 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -3.30% |
| daily turnover | 4.4% |
| cost-model cost a year | 2.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -5.75% / 3.16% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.40 | -0.27 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | -0.41 | -0.27 |
| residual Sharpe after momentum and reversal | -0.39 | -0.31 |
| Sharpe, gross, returns clipped at ±30% | -0.21 | -0.09 |
| rank IC x 100 | 0.32 | 0.53 |
| IC t-stat | 0.60 | 1.31 |
| P&L t-stat, gross, unsmoothed | -0.53 | -0.37 |
| Sharpe, gross, best-net half-life | -0.40 | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 | -0.37 |
| best-net half-life | 2 | 0 |
| style R² | 0.07 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.40 | **-0.39** | -0.16 | 0.12 | 0.03 |
| unsmoothed (h0) | -0.41 | -0.40 | -0.16 | 0.13 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.10 | 0.04 | -0.03 | 0.01 | -0.06 | -0.14 | -0.09 | 0.05 | -0.06 | -0.06 | -0.05 | 0.02 | 0.02 | 0.08 | 0.07 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | -0.41 | -3.44% | 0.65% | 5.1% |
| 2 | -0.53 | -0.40 | -3.30% | 0.56% | 4.4% |
| 5 | -0.54 | -0.42 | -3.40% | 0.53% | 4.2% |
| 10 | -0.60 | -0.48 | -3.74% | 0.51% | 4.1% |
| 20 | -0.70 | -0.58 | -4.30% | 0.49% | 3.9% |
| 40 | -0.84 | -0.72 | -4.99% | 0.47% | 3.7% |
| 60 | -0.93 | -0.80 | -5.27% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.43 | 0.25 | 0.32 | 0.31 | 0.21 | 0.29 | 0.33 | 0.28 | 0.44 | 0.38 | 0.38 | 0.40 | 0.41 | 0.53 | 0.67 | 0.59 | 0.59 | 0.48 | 0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.42 | 0.70 | 0.57 | 0.81 | 0.66 | 0.70 | 0.57 |
| 2023 | -0.80 | -1.77 | -1.91 | -1.95 | -2.10 | -1.77 | -1.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.40

- Top 1% of name-days: 169% of the gross P&L (60% of the absolute contributions); top 10 names: 112%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -1.27% against -2.49%).
- Against the market: long side -5.75% a year (Sharpe -1.02), short side 3.16% (Sharpe 0.61; positive = its names lagged the market); long share 222%. Raw: long -4.92%, short 2.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 240% | -5.98% | -1.35 | 0.32 |
| mid | -152% | 3.79% | 0.92 | 0.38 |
| high | 12% | -0.30% | -0.07 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | 2.906% | -116.6% | 421 |
| MRVI@2020-11-20 | MRVI | -2.418% | 97.1% | 460 |
| MARA@2014-07-28 | MARA | -1.814% | 72.8% | 481 |
| CDLX@2018-02-09 | CDLX | -1.686% | 67.7% | 293 |
| CELH@2017-05-24 | CELH | 1.380% | -55.4% | 501 |
| ARVN@2018-09-27 | ARVN | -1.175% | 47.2% | 501 |
| COMM@2013-10-25 | COMM | -1.091% | 43.8% | 353 |
| WTI@2005-01-28 | WTI | 1.043% | -41.9% | 186 |
| VAL@2021-05-03 | VAL | 1.012% | -40.6% | 418 |
| CCC@2018-11-02 | CLVT | -0.952% | 38.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-02 | CDLX@2018-02-09 | CDLX | 0.04218 | -53.4% | -2.2528% | 45.5% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.02312 | 79.2% | -1.8315% | 37.0% |  |
| 2022-11-10 | CDLX@2018-02-09 | CDLX | 0.03805 | 33.2% | 1.2648% | -25.5% |  |
| 2022-11-03 | CDLX@2018-02-09 | CDLX | 0.04239 | 24.6% | 1.0433% | -21.1% |  |
| 2022-11-11 | CDLX@2018-02-09 | CDLX | 0.03678 | 23.1% | 0.8499% | -17.2% |  |
| 2023-11-08 | MRVI@2020-11-20 | MRVI | 0.02460 | -31.7% | -0.7796% | 15.7% |  |
| 2023-05-22 | ICPT@2012-10-11 | ICPT | -0.02573 | -29.7% | 0.7647% | -15.4% |  |
| 2022-11-04 | CDLX@2018-02-09 | CDLX | 0.04097 | -18.1% | -0.7435% | 15.0% |  |
| 2022-12-13 | MRNA@2018-12-07 | MRNA | 0.03699 | 19.6% | 0.7259% | -14.7% |  |
| 2023-02-15 | MARA@2014-07-28 | MARA | -0.03904 | 18.3% | -0.7145% | 14.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.41

- Top 1% of name-days: 144% of the gross P&L (60% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -1.31% against -2.54%).
- Against the market: long side -6.04% a year (Sharpe -1.07), short side 3.40% (Sharpe 0.66; positive = its names lagged the market); long share 229%. Raw: long -5.21%, short 2.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 252% | -6.42% | -1.44 | 0.32 |
| mid | -144% | 3.67% | 0.90 | 0.38 |
| high | -8% | 0.21% | 0.05 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | 2.765% | -108.7% | 421 |
| MRVI@2020-11-20 | MRVI | -2.426% | 95.4% | 460 |
| CDLX@2018-02-09 | CDLX | -1.678% | 66.0% | 293 |
| CELH@2017-05-24 | CELH | 1.393% | -54.8% | 501 |
| ARVN@2018-09-27 | ARVN | -1.243% | 48.9% | 501 |
| MARA@2014-07-28 | MARA | -1.149% | 45.2% | 481 |
| COMM@2013-10-25 | COMM | -1.054% | 41.4% | 353 |
| WTI@2005-01-28 | WTI | 1.015% | -39.9% | 186 |
| VAL@2021-05-03 | VAL | 0.999% | -39.3% | 418 |
| PLUG@2004-01-02 | PLUG | 0.998% | -39.2% | 482 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-02 | CDLX@2018-02-09 | CDLX | 0.04221 | -53.4% | -2.2541% | 44.6% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.02312 | 79.2% | -1.8317% | 36.2% |  |
| 2022-11-10 | CDLX@2018-02-09 | CDLX | 0.03709 | 33.2% | 1.2329% | -24.4% |  |
| 2022-11-03 | CDLX@2018-02-09 | CDLX | 0.04242 | 24.6% | 1.0441% | -20.6% |  |
| 2022-11-11 | CDLX@2018-02-09 | CDLX | 0.03405 | 23.1% | 0.7868% | -15.6% |  |
| 2023-11-08 | MRVI@2020-11-20 | MRVI | 0.02459 | -31.7% | -0.7793% | 15.4% |  |
| 2023-05-22 | ICPT@2012-10-11 | ICPT | -0.02531 | -29.7% | 0.7523% | -14.9% |  |
| 2022-11-04 | CDLX@2018-02-09 | CDLX | 0.04089 | -18.1% | -0.7421% | 14.7% |  |
| 2022-12-13 | MRNA@2018-12-07 | MRNA | 0.03696 | 19.6% | 0.7254% | -14.3% |  |
| 2023-02-15 | MARA@2014-07-28 | MARA | -0.03908 | 18.3% | -0.7153% | 14.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.52 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **2,892**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
