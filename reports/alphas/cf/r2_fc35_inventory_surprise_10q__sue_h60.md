# r2_fc35_inventory_surprise_10q__sue_h60

__sue (residualised on eps_sue and revenue_sue) at DECAY 60; other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.66** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.62 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.62 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 10% / 68% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 0.67 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 0.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.09 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.67% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.36 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.06 | -0.33 |
| residual Sharpe after momentum and reversal | 0.62 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.32 |
| rank IC x 100 | 0.07 | 0.05 |
| IC t-stat | 0.67 | 0.49 |
| P&L t-stat, gross, unsmoothed | -0.09 | -0.51 |
| Sharpe, gross, best-net half-life | 0.66 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.08 |
| best-net half-life | 20 | 20 |
| style R² | 0.24 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.66 | **0.62** | 0.18 | 0.02 | 0.19 |
| unsmoothed (h0) | -0.06 | -0.18 | 0.17 | 0.02 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.14 | 0.17 | -0.08 | 0.05 | -0.05 | 0.41 | -0.01 | -0.10 | 0.11 | -0.04 | 0.00 | 0.01 | -0.02 | 0.12 | 0.24 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | -0.06 | -1.42% | 1.06% | 8.4% |
| 2 | -0.38 | 0.10 | -0.77% | 0.72% | 5.7% |
| 5 | 0.02 | 0.41 | 0.04% | 0.54% | 4.3% |
| 10 | 0.30 | 0.63 | 0.61% | 0.43% | 3.5% |
| 20 | 0.37 | 0.66 | 0.78% | 0.36% | 2.9% |
| 40 | 0.26 | 0.54 | 0.55% | 0.33% | 2.6% |
| 60 | 0.14 | 0.41 | 0.29% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.09 | 0.07 | 0.10 | 0.10 | 0.11 | 0.14 | 0.13 | 0.15 | 0.18 | 0.20 | 0.18 | 0.12 | 0.15 | 0.14 | 0.13 | 0.16 | 0.14 | 0.13 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.03 | 0.23 | -0.05 | -0.50 | -1.08 | 0.23 | -0.05 |
| 2023 | 0.17 | 1.19 | 0.88 | 0.54 | -0.21 | 1.19 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.66

- Top 1% of name-days: 2% of the gross P&L (10% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.29% against 1.39%).
- Against the market: long side 0.78% a year (Sharpe 0.32), short side 0.67% (Sharpe 0.26; positive = its names lagged the market); long share 54%. Raw: long 1.67%, short -0.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.03% | 0.02 | 0.34 |
| mid | 45% | 0.62% | 0.63 | 0.31 |
| high | 53% | 0.74% | 0.61 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CUTR@2004-03-31 | CUTR | 0.291% | 20.9% | 461 |
| AEHR@2004-01-02 | AEHR | 0.263% | 18.9% | 501 |
| NVDA@2004-01-02 | NVDA | -0.204% | -14.7% | 501 |
| WFRD@2021-06-02 | WFRD | 0.203% | 14.6% | 397 |
| PLUG@2004-01-02 | PLUG | 0.203% | 14.6% | 482 |
| ACLS@2004-01-02 | ACLS | 0.190% | 13.6% | 501 |
| AMBA@2012-10-10 | AMBA | 0.188% | 13.5% | 501 |
| TWP@2004-01-02 | TREX | -0.180% | -13.0% | 501 |
| CROX@2006-02-08 | CROX | -0.179% | -12.9% | 501 |
| SMCI@2007-03-29 | SMCI | 0.173% | 12.4% | 376 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00352 | -83.1% | 0.2929% | 10.6% | yes |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00265 | 93.9% | 0.2490% | 9.0% |  |
| 2022-03-02 | JWN@2004-01-02 | JWN | -0.00444 | 37.8% | -0.1681% | -6.1% |  |
| 2023-10-13 | OM@2020-09-15 | OM | 0.00311 | -49.9% | -0.1554% | -5.6% |  |
| 2023-10-11 | SILK@2019-04-04 | SILK | 0.00311 | -49.0% | -0.1526% | -5.5% |  |
| 2022-05-04 | TMDX@2019-05-02 | TMDX | -0.00372 | 40.3% | -0.1502% | -5.4% |  |
| 2022-05-04 | PRTS@2007-02-09 | PRTS | -0.00504 | 27.2% | -0.1372% | -5.0% |  |
| 2022-03-01 | AMBA@2012-10-10 | AMBA | -0.00417 | -31.3% | 0.1305% | 4.7% |  |
| 2023-11-24 | IRBT@2005-11-09 | IRBT | 0.00321 | 39.1% | 0.1254% | 4.5% |  |
| 2023-05-04 | FARO@2004-01-02 | FARO | 0.00271 | -43.5% | -0.1179% | -4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 617% of the gross P&L (9% of the absolute contributions); top 10 names: -328%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.08% against -0.11%).
- Against the market: long side 0.68% a year (Sharpe 0.29), short side -0.74% (Sharpe -0.28; positive = its names lagged the market); long share -1318%. Raw: long 1.57%, short -1.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 609% | -0.68% | -0.51 | 0.34 |
| mid | -709% | 0.79% | 0.75 | 0.31 |
| high | 200% | -0.22% | -0.20 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OM@2020-09-15 | OM | -0.266% | 237.3% | 143 |
| CUTR@2004-03-31 | CUTR | 0.256% | -227.9% | 392 |
| SMCI@2007-03-29 | SMCI | 0.222% | -197.8% | 336 |
| SGH@2017-05-24 | SGH | 0.179% | -159.5% | 463 |
| TSE@2014-06-12 | TSE | -0.172% | 153.8% | 458 |
| ZBRA@2004-01-02 | ZBRA | -0.151% | 135.0% | 467 |
| FLWS@2004-01-02 | FLWS | 0.151% | -134.7% | 275 |
| AMBA@2012-10-10 | AMBA | 0.150% | -134.1% | 378 |
| WDC@2004-01-02 | WDC | -0.141% | 125.5% | 459 |
| TWST@2018-10-31 | TWST | 0.140% | -125.1% | 60 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00318 | -83.1% | 0.2643% | -118.6% | yes |
| 2023-10-13 | OM@2020-09-15 | OM | 0.00337 | -49.9% | -0.1683% | 75.5% |  |
| 2023-02-03 | JWN@2004-01-02 | JWN | 0.00616 | 24.8% | 0.1526% | -68.5% |  |
| 2022-05-04 | TMDX@2019-05-02 | TMDX | -0.00376 | 40.3% | -0.1517% | 68.1% |  |
| 2022-11-09 | GTLS@2006-07-26 | GTLS | 0.00405 | -35.6% | -0.1441% | 64.6% |  |
| 2022-02-22 | ARM@2004-01-02 | MTOR | -0.00324 | 43.8% | -0.1420% | 63.7% |  |
| 2022-05-04 | PRTS@2007-02-09 | PRTS | -0.00510 | 27.2% | -0.1386% | 62.2% |  |
| 2023-10-11 | SILK@2019-04-04 | SILK | 0.00273 | -49.0% | -0.1339% | 60.1% |  |
| 2022-11-10 | NSTG@2013-06-26 | NSTG | -0.00517 | 24.9% | -0.1289% | 57.8% |  |
| 2023-08-14 | X@2004-01-02 | X | 0.00333 | 36.8% | 0.1224% | -54.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.17 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **6,588**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
