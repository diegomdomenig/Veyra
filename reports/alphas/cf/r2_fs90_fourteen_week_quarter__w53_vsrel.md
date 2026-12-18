# r2_fs90_fourteen_week_quarter__w53_vsrel

As __w53, ranked only among names with an expected release in the same window; names outside NaN.

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.29 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.25 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 144% / 65% / 153% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.32 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0038 / -0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.37 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -1.20 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 17.6% |
| cost-model cost a year | 17.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 6.68% / -3.41% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 63% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.54 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.27 | 0.27 |
| residual Sharpe after momentum and reversal | 0.29 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.48 |
| rank IC x 100 | -0.11 | -0.19 |
| IC t-stat | -0.32 | -0.98 |
| P&L t-stat, gross, unsmoothed | 0.37 | 0.37 |
| Sharpe, gross, best-net half-life | 0.29 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.42 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.29 | **0.29** | 0.01 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.27 | 0.28 | -0.05 | -0.15 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | 0.05 | 0.09 | -0.03 | -0.02 | 0.00 | 0.01 | -0.04 | -0.00 | -0.02 | -0.07 | -0.02 | -0.01 | 0.00 | 0.02 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.27 | -0.23% | 3.46% | 27.4% |
| 2 | 0.08 | 0.29 | 0.89% | 2.22% | 17.6% |
| 5 | -0.31 | -0.11 | -2.82% | 1.59% | 12.6% |
| 10 | -0.53 | -0.33 | -3.92% | 1.23% | 9.8% |
| 20 | -0.78 | -0.54 | -3.05% | 0.69% | 5.4% |
| 40 | -0.40 | -0.14 | -1.16% | 0.51% | 4.0% |
| 60 | -0.06 | 0.21 | -0.16% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.04 | -0.07 | -0.04 | -0.01 | 0.15 | 0.28 | 0.30 | 0.51 | 0.43 | 0.24 | 0.16 | 0.03 | 0.25 | 0.13 | -0.15 | -0.49 | -0.46 | -0.27 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.55 | 0.51 | 0.24 | 0.73 | 0.38 | 0.51 | 0.24 |
| 2023 | -0.81 | 0.15 | -0.03 | -0.05 | -0.30 | 0.15 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.29

- Top 1% of name-days: 144% of the gross P&L (65% of the absolute contributions); top 10 names: 153%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 2.76% against 3.29%).
- Against the market: long side 6.68% a year (Sharpe 0.77), short side -3.41% (Sharpe -0.35; positive = its names lagged the market); long share 204%. Raw: long 9.98%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | -0.64% | -0.07 | 0.25 |
| mid | 178% | 5.86% | 0.89 | 0.22 |
| high | -59% | -1.93% | -0.39 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SCS@2004-01-02 | SCS | 5.304% | 161.2% | 117 |
| MLHR@2004-01-02 | MLKN | -4.253% | -129.2% | 122 |
| SVFC@2021-03-09 | SYM | 3.771% | 114.6% | 28 |
| FLWS@2004-01-02 | FLWS | 2.171% | 66.0% | 278 |
| PDCO@2004-01-02 | PDCO | 1.749% | 53.1% | 169 |
| GMS@2016-05-26 | GMS | -1.716% | -52.2% | 163 |
| SAM@2004-01-02 | SAM | 1.651% | 50.2% | 276 |
| TTEK@2004-01-02 | TTEK | -1.541% | -46.8% | 238 |
| PFGC@2015-10-01 | PFGC | -1.054% | -32.0% | 266 |
| ADBE@2004-01-02 | ADBE | -1.052% | -32.0% | 114 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-27 | MLHR@2004-01-02 | MLKN | -0.30428 | 28.0% | -8.5166% | -130.2% |  |
| 2023-09-20 | SCS@2004-01-02 | SCS | 0.32580 | 19.3% | 6.2867% | 96.1% |  |
| 2023-11-21 | SVFC@2021-03-09 | SYM | 0.14219 | 40.2% | 5.7091% | 87.3% |  |
| 2022-11-10 | TTEK@2004-01-02 | TTEK | -0.24048 | 15.7% | -3.7677% | -57.6% |  |
| 2022-06-22 | LZB@2004-01-02 | LZB | 0.40282 | 7.9% | 3.1722% | 48.5% |  |
| 2022-06-16 | LZB@2004-01-02 | LZB | 0.37471 | -6.9% | -2.5858% | -39.5% |  |
| 2023-09-14 | MLHR@2004-01-02 | MLKN | -0.33223 | 6.7% | -2.2161% | -33.9% |  |
| 2022-04-26 | ROLL@2005-08-10 | ROLL | -0.40333 | -5.4% | 2.1629% | 33.1% |  |
| 2022-09-01 | PDCO@2004-01-02 | PDCO | -0.32812 | -6.5% | 2.1177% | 32.4% |  |
| 2022-03-23 | ADBE@2004-01-02 | ADBE | -0.22381 | -9.3% | 2.0896% | 31.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 189% of the gross P&L (55% of the absolute contributions); top 10 names: 189%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 2.89% against 3.38%).
- Against the market: long side 3.52% a year (Sharpe 0.40), short side -0.15% (Sharpe -0.01; positive = its names lagged the market); long share 105%. Raw: long 6.81%, short -3.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -129% | -4.37% | -0.49 | 0.19 |
| mid | 161% | 5.43% | 0.70 | 0.19 |
| high | 69% | 2.32% | 0.36 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MLHR@2004-01-02 | MLKN | -5.227% | -154.8% | 37 |
| SCS@2004-01-02 | SCS | 5.036% | 149.2% | 39 |
| SVFC@2021-03-09 | SYM | 4.171% | 123.6% | 21 |
| PSTG@2015-10-07 | PSTG | 3.454% | 102.3% | 82 |
| TTEK@2004-01-02 | TTEK | -2.980% | -88.3% | 72 |
| EAT@2004-01-02 | EAT | -2.243% | -66.4% | 76 |
| ROLL@2005-08-10 | RBC | 2.064% | 61.1% | 101 |
| PDCO@2004-01-02 | PDCO | 1.908% | 56.5% | 68 |
| SAM@2004-01-02 | SAM | 1.739% | 51.5% | 94 |
| GMS@2016-05-26 | GMS | -1.528% | -45.3% | 63 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-27 | MLHR@2004-01-02 | MLKN | -0.31174 | 28.0% | -8.7255% | -130.0% |  |
| 2023-03-02 | PSTG@2015-10-07 | PSTG | -0.42670 | -15.1% | 6.4620% | 96.3% |  |
| 2022-11-10 | TTEK@2004-01-02 | TTEK | -0.40240 | 15.7% | -6.3045% | -93.9% |  |
| 2023-11-21 | SVFC@2021-03-09 | SYM | 0.15189 | 40.2% | 6.0986% | 90.9% |  |
| 2023-09-20 | SCS@2004-01-02 | SCS | 0.31402 | 19.3% | 6.0594% | 90.3% |  |
| 2022-06-22 | LZB@2004-01-02 | LZB | 0.43746 | 7.9% | 3.4450% | 51.3% |  |
| 2022-06-16 | LZB@2004-01-02 | LZB | 0.37555 | -6.9% | -2.5916% | -38.6% |  |
| 2022-08-11 | RRGB@2004-01-02 | RRGB | 0.14038 | -18.1% | -2.5439% | -37.9% |  |
| 2022-03-23 | ADBE@2004-01-02 | ADBE | -0.26181 | -9.3% | 2.4444% | 36.4% |  |
| 2023-09-14 | MLHR@2004-01-02 | MLKN | -0.35384 | 6.7% | -2.3603% | -35.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.04 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **4,460**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
