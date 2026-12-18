# r2_pm2_resid_mom_pca__common_k5_large

PCA factor part (5 factors), only the more liquid half.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 15% / 11% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 3.04 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 3.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.00 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.33 |
| annual return, net of 5 bps | 1.50% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 1.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.47 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.47 |
| residual Sharpe after momentum and reversal | 0.50 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.51 |
| rank IC x 100 | 0.33 | 0.53 |
| IC t-stat | 3.04 | 3.16 |
| P&L t-stat, gross, unsmoothed | 2.00 | 1.43 |
| Sharpe, gross, best-net half-life | 0.59 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.29 |
| best-net half-life | 5 | 2 |
| style R² | 0.26 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **0.50** | 0.42 | 0.00 | 0.24 |
| unsmoothed (h0) | 0.62 | 0.50 | 0.42 | 0.00 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | -0.11 | 0.05 | 0.01 | -0.06 | 0.41 | 0.04 | 0.18 | 0.15 | -0.20 | -0.21 | -0.18 | -0.07 | 0.05 | 0.26 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.62 | 0.94% | 1.17% | 9.3% |
| 2 | 0.39 | 0.61 | 1.46% | 0.59% | 4.7% |
| 5 | 0.40 | 0.59 | 1.50% | 0.45% | 3.6% |
| 10 | 0.36 | 0.53 | 1.32% | 0.39% | 3.1% |
| 20 | 0.28 | 0.45 | 1.04% | 0.34% | 2.7% |
| 40 | 0.23 | 0.38 | 0.82% | 0.31% | 2.5% |
| 60 | 0.23 | 0.38 | 0.82% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.31 | 0.32 | 0.31 | 0.32 | 0.34 | 0.34 | 0.35 | 0.35 | 0.33 | 0.35 | 0.33 | 0.32 | 0.30 | 0.32 | 0.30 | 0.30 | 0.30 | 0.30 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | -0.17 | -0.65 | -0.17 | -0.65 | -0.24 | -0.49 |
| 2013 | 0.38 | 1.64 | 1.24 | 1.64 | 1.24 | 1.77 | 1.57 |
| 2014 | 0.17 | 0.59 | 0.07 | 0.59 | 0.07 | 0.26 | 0.02 |
| 2015 | 0.98 | 1.42 | 1.17 | 1.42 | 1.17 | 1.53 | 1.39 |
| 2016 | 0.01 | -0.11 | -0.58 | -0.11 | -0.58 | -0.28 | -0.52 |
| 2017 | 0.26 | 0.04 | -0.43 | 0.04 | -0.43 | -0.23 | -0.48 |
| 2018 | 0.28 | 1.16 | 0.45 | 1.16 | 0.45 | 0.87 | 0.56 |
| 2019 | 0.78 | 0.86 | 0.45 | 0.86 | 0.45 | 0.87 | 0.68 |
| 2020 | 0.32 | 1.08 | 0.82 | 1.08 | 0.82 | 1.12 | 0.97 |
| 2021 | -0.00 | -0.21 | -0.47 | -0.21 | -0.47 | -0.12 | -0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: 32% of the gross P&L (15% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 2.36% against 2.36%).
- Against the market: long side 0.85% a year (Sharpe 0.29), short side 1.46% (Sharpe 0.50; positive = its names lagged the market); long share 37%. Raw: long 8.72%, short -6.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 21% | 0.50% | 0.30 | 0.33 |
| high | 79% | 1.86% | 0.67 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GMCR@2004-01-02 |  | -0.113% | -4.8% | 1068 |
| APPN@2017-05-25 | APPN | 0.077% | 3.3% | 561 |
| PLAY@2014-10-10 | PLAY | 0.074% | 3.1% | 1370 |
| APPY@2007-08-28 | RIOT | 0.074% | 3.1% | 312 |
| AMC@2013-12-18 | AMC | 0.072% | 3.0% | 559 |
| CVNA@2017-04-28 | CVNA | 0.069% | 2.9% | 768 |
| BLNK@2018-02-14 | BLNK | 0.068% | 2.9% | 335 |
| EQT@2004-01-02 | EQT | -0.066% | -2.8% | 2517 |
| IPOA@2017-09-29 | SPCE | 0.066% | 2.8% | 518 |
| QSC@2004-01-02 |  | -0.066% | -2.8% | 670 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00413 | 95.2% | 0.3937% | 1.7% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | 0.00705 | 53.2% | 0.3754% | 1.6% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00616 | -52.9% | 0.3261% | 1.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00442 | 70.5% | -0.3115% | -1.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00313 | 97.6% | 0.3061% | 1.3% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | 0.00394 | 65.5% | 0.2582% | 1.1% |  |
| 2014-04-21 | AVII@2004-01-02 | SRPT | -0.00648 | 39.3% | -0.2546% | -1.1% |  |
| 2021-02-23 | WKHS@2016-01-07 | WKHS | 0.00523 | -47.5% | -0.2483% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00172 | 140.1% | -0.2413% | -1.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00344 | 68.6% | 0.2362% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.18 | 0.65 |

## Trials

Trials in this window, every evaluation counted: **9,256**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
