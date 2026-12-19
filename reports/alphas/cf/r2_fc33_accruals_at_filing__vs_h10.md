# r2_fc33_accruals_at_filing__vs_h10

The main held 10 sessions, sized by inverse volatility.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.16** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.18 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.00 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 11% / 16% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.90 |
| IC t-stat (Newey-West, 10 lags) | 1.99 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.64 |
| Sharpe, net, traded one session later | 0.60 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.75% / -0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 1.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.17 | -0.44 |
| residual Sharpe after momentum and reversal | 1.18 | 1.17 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.89 |
| rank IC x 100 | 0.26 | 0.16 |
| IC t-stat | 1.99 | 1.27 |
| P&L t-stat, gross, unsmoothed | -0.22 | -0.54 |
| Sharpe, gross, best-net half-life | 1.16 | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 | 0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.16 | **1.18** | 0.02 | -0.03 | 0.02 |
| unsmoothed (h0) | -0.17 | -0.18 | 0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | 0.01 | 0.22 | 0.10 | 0.10 | -0.07 | 0.05 | 0.11 | -0.07 | -0.01 | -0.23 | -0.29 | -0.34 | -0.28 | -0.01 | 0.27 | 1.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.77 | -0.17 | -4.97% | 4.31% | 34.2% |
| 2 | -1.51 | -0.25 | -3.13% | 2.42% | 19.2% |
| 5 | -0.75 | 0.35 | -1.24% | 1.60% | 12.7% |
| 10 | -0.39 | 0.65 | -0.60% | 1.36% | 10.8% |
| 20 | 0.38 | 1.05 | 0.50% | 0.64% | 5.1% |
| 40 | 0.32 | 0.87 | 0.46% | 0.53% | 4.2% |
| 60 | 0.64 | 1.16 | 0.89% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.13 | 0.09 | -0.01 | 0.07 | 0.09 | 0.10 | 0.11 | 0.15 | 0.16 | 0.17 | 0.13 | 0.05 | 0.02 | 0.01 | -0.10 | -0.13 | -0.05 | 0.02 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.10 | 1.29 | 0.83 | -1.88 | -3.35 | 1.29 | 0.83 |
| 2023 | 0.64 | 1.04 | 0.36 | 1.87 | 0.11 | 1.04 | 0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.16

- Top 1% of name-days: 47% of the gross P&L (11% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 1.36% against 1.63%).
- Against the market: long side 1.75% a year (Sharpe 1.02), short side -0.13% (Sharpe -0.08; positive = its names lagged the market); long share 108%. Raw: long 2.64%, short -1.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.09% | -0.11 | 0.33 |
| mid | 23% | 0.38% | 0.45 | 0.32 |
| high | 82% | 1.34% | 2.09 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.148% | 9.1% | 501 |
| RETA@2016-05-26 |  | 0.108% | 6.6% | 439 |
| UBNT@2011-10-14 | UI | 0.095% | 5.8% | 501 |
| WFRD@2021-06-02 | WFRD | -0.092% | -5.7% | 357 |
| MAXR@2017-10-10 |  | 0.077% | 4.7% | 355 |
| EGHT@2004-01-02 | EGHT | -0.075% | -4.6% | 145 |
| LESL@2020-10-29 | LESL | 0.074% | 4.5% | 373 |
| IPAR@2004-01-02 | IPAR | -0.070% | -4.3% | 501 |
| ESTA@2018-07-19 | ESTA | 0.070% | 4.3% | 209 |
| OM@2020-09-15 | OM | -0.069% | -4.2% | 124 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00111 | 268.1% | 0.2978% | 9.2% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00112 | 124.8% | 0.1399% | 4.3% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00120 | 109.2% | 0.1306% | 4.0% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00138 | 79.2% | -0.1091% | -3.4% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00079 | 135.8% | 0.1076% | 3.3% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00119 | 82.8% | -0.0984% | -3.0% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00143 | 68.4% | -0.0975% | -3.0% |  |
| 2022-05-09 | RES@2004-01-02 | RES | -0.00649 | -14.0% | 0.0912% | 2.8% |  |
| 2023-06-30 | CBAY@2014-06-20 | CBAY | 0.00224 | 39.7% | 0.0888% | 2.7% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | 0.00149 | -56.9% | -0.0849% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: 371% of the gross P&L (22% of the absolute contributions); top 10 names: 508%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.47% against -0.49%).
- Against the market: long side 1.97% a year (Sharpe 0.62), short side -2.46% (Sharpe -0.79; positive = its names lagged the market); long share -406%. Raw: long 2.36%, short -2.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -129% | 0.63% | 0.34 | 0.20 |
| mid | 227% | -1.11% | -0.65 | 0.20 |
| high | 3% | -0.01% | -0.01 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.847% | 173.4% | 75 |
| DOCU@2018-04-27 | DOCU | 0.426% | -87.3% | 70 |
| AGYS@2004-01-02 | AGYS | -0.390% | 79.9% | 77 |
| LOVE@2018-06-27 | LOVE | 0.364% | -74.6% | 59 |
| JWN@2004-01-02 | JWN | -0.360% | 73.8% | 77 |
| DDS@2004-01-02 | DDS | -0.347% | 71.2% | 80 |
| RH@2012-11-02 | RH | -0.342% | 70.0% | 74 |
| PVH@2004-01-02 | PVH | -0.329% | 67.4% | 70 |
| JDSU@2004-01-02 | VIAV | -0.328% | 67.3% | 80 |
| BYND@2019-05-02 | BYND | -0.324% | 66.4% | 80 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-03-28 | GME@2004-01-02 | GME | -0.03227 | 24.8% | -0.7993% | 82.4% |  |
| 2022-03-22 | GME@2004-01-02 | GME | -0.01963 | 30.7% | -0.6031% | 62.2% |  |
| 2023-03-31 | GRPN@2011-11-04 | GRPN | 0.02041 | 24.9% | 0.5086% | -52.4% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00346 | 135.8% | -0.4693% | 48.4% |  |
| 2022-12-02 | AVXL@2015-10-28 | AVXL | 0.01267 | 35.9% | 0.4543% | -46.8% |  |
| 2022-06-16 | JWN@2004-01-02 | JWN | 0.04516 | -9.5% | -0.4282% | 44.1% |  |
| 2022-04-25 | EFX@2004-01-02 | EFX | -0.08715 | 4.8% | -0.4195% | 43.2% |  |
| 2022-04-25 | BHI@2004-01-02 | BKR | -0.09230 | -4.5% | 0.4185% | -43.1% |  |
| 2022-03-29 | LCA@2019-06-06 | GNOG | -0.03691 | 10.9% | -0.4016% | 41.4% |  |
| 2022-10-25 | SNAP@2017-03-02 | SNAP | -0.02498 | 15.5% | -0.3878% | 40.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.20 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **6,028**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
