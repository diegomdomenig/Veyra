# r2_pm2_resid_mom_pca__common_k5_large

PCA factor part (5 factors), only the more liquid half.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 15% / 16% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 2.97 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0055 / 3.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.14 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.38 |
| annual return, net of 5 bps | 1.69% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 1.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.50 |
| residual Sharpe after momentum and reversal | 0.55 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.54 |
| rank IC x 100 | 0.33 | 0.55 |
| IC t-stat | 2.97 | 3.25 |
| P&L t-stat, gross, unsmoothed | 2.14 | 1.53 |
| Sharpe, gross, best-net half-life | 0.64 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.33 |
| best-net half-life | 5 | 2 |
| style R² | 0.26 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **0.55** | 0.42 | 0.01 | 0.25 |
| unsmoothed (h0) | 0.67 | 0.55 | 0.42 | 0.01 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | -0.12 | 0.03 | 0.01 | -0.04 | 0.42 | 0.04 | 0.19 | 0.15 | -0.13 | -0.20 | -0.18 | -0.06 | 0.07 | 0.26 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.30 | 0.67 | 1.14% | 1.16% | 9.2% |
| 2 | 0.44 | 0.66 | 1.65% | 0.60% | 4.7% |
| 5 | 0.45 | 0.64 | 1.69% | 0.46% | 3.6% |
| 10 | 0.41 | 0.58 | 1.52% | 0.39% | 3.1% |
| 20 | 0.33 | 0.49 | 1.22% | 0.34% | 2.7% |
| 40 | 0.27 | 0.42 | 0.97% | 0.32% | 2.5% |
| 60 | 0.26 | 0.41 | 0.94% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.31 | 0.33 | 0.34 | 0.33 | 0.34 | 0.34 | 0.36 | 0.36 | 0.35 | 0.35 | 0.34 | 0.33 | 0.32 | 0.31 | 0.30 | 0.29 | 0.30 | 0.29 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | -0.31 | -0.80 | -0.31 | -0.80 | -0.34 | -0.59 |
| 2013 | 0.35 | 1.67 | 1.28 | 1.67 | 1.28 | 1.80 | 1.60 |
| 2014 | 0.11 | 0.59 | 0.07 | 0.59 | 0.07 | 0.25 | -0.00 |
| 2015 | 1.01 | 1.46 | 1.20 | 1.46 | 1.20 | 1.55 | 1.41 |
| 2016 | 0.01 | 0.02 | -0.45 | 0.02 | -0.45 | -0.13 | -0.37 |
| 2017 | 0.27 | 0.08 | -0.39 | 0.08 | -0.39 | -0.22 | -0.47 |
| 2018 | 0.30 | 1.30 | 0.61 | 1.30 | 0.61 | 0.99 | 0.68 |
| 2019 | 0.81 | 0.91 | 0.52 | 0.91 | 0.52 | 0.95 | 0.76 |
| 2020 | 0.32 | 1.15 | 0.90 | 1.15 | 0.90 | 1.21 | 1.06 |
| 2021 | -0.01 | -0.17 | -0.43 | -0.17 | -0.43 | -0.07 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: 33% of the gross P&L (15% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 2.53% against 2.55%).
- Against the market: long side 1.00% a year (Sharpe 0.34), short side 1.49% (Sharpe 0.52; positive = its names lagged the market); long share 40%. Raw: long 8.84%, short -6.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 21% | 0.54% | 0.32 | 0.33 |
| high | 79% | 2.00% | 0.71 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GMCR@2004-01-02 |  | -0.114% | -4.5% | 1068 |
| APPY@2007-08-28 | RIOT | 0.079% | 3.1% | 312 |
| APPN@2017-05-25 | APPN | 0.078% | 3.1% | 561 |
| PLAY@2014-10-10 | PLAY | 0.074% | 2.9% | 1369 |
| AMC@2013-12-18 | AMC | 0.072% | 2.8% | 554 |
| AUY@2004-01-02 | AUY | 0.071% | 2.8% | 945 |
| CVNA@2017-04-28 | CVNA | 0.070% | 2.7% | 768 |
| IACI@2004-01-02 | IAC | 0.069% | 2.7% | 2494 |
| EQT@2004-01-02 | EQT | -0.068% | -2.7% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.068% | 2.7% | 335 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00415 | 95.2% | 0.3949% | 1.6% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | 0.00705 | 53.2% | 0.3754% | 1.5% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00608 | -52.9% | 0.3219% | 1.3% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00447 | 70.5% | -0.3150% | -1.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00303 | 97.6% | 0.2962% | 1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00202 | 140.1% | -0.2824% | -1.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00383 | 68.6% | 0.2627% | 1.0% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | 0.00393 | 65.5% | 0.2572% | 1.0% |  |
| 2021-02-23 | WKHS@2016-01-07 | WKHS | 0.00517 | -47.5% | -0.2455% | -1.0% |  |
| 2014-04-21 | AVII@2004-01-02 | SRPT | -0.00624 | 39.3% | -0.2449% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.17 | 0.66 |

## Trials

Trials in this window, every evaluation counted: **3,502**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
