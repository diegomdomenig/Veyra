# r2_ps14_liq_matched_horizon_rev__1530_slow_z5

-Z_5 ending at 15:30 only in the slowest third.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.10** |
| Sharpe, gross, unsmoothed | 1.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.10 / 1.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 2.56 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 1.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.99 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.16 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 8.8% |
| cost-model cost a year | 2.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / 0.39% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.92 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.10 | 0.92 |
| residual Sharpe after momentum and reversal | 0.75 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.92 |
| rank IC x 100 | 0.18 | 0.22 |
| IC t-stat | 2.56 | 2.46 |
| P&L t-stat, gross, unsmoothed | 2.99 | 2.69 |
| Sharpe, gross, best-net half-life | 0.66 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.22 |
| best-net half-life | 40 | 40 |
| style R² | 0.59 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.10 | **0.75** | 0.02 | 0.52 | 0.57 |
| unsmoothed (h0) | 1.10 | 0.75 | 0.02 | 0.52 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.27 | -0.11 | -0.14 | 0.11 | 0.13 | -0.56 | -0.39 | -0.22 | -0.26 | 0.28 | 0.34 | 0.26 | 0.26 | -0.17 | 0.59 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.16 | 1.10 | -5.58% | 8.16% | 64.8% |
| 2 | -0.80 | 1.02 | -2.03% | 4.35% | 34.6% |
| 5 | -0.40 | 0.93 | -0.99% | 3.02% | 24.0% |
| 10 | -0.11 | 0.92 | -0.26% | 2.20% | 17.5% |
| 20 | 0.07 | 0.85 | 0.16% | 1.57% | 12.4% |
| 40 | 0.08 | 0.66 | 0.20% | 1.11% | 8.8% |
| 60 | 0.04 | 0.53 | 0.10% | 0.92% | 7.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.03 | 0.05 | 0.03 | -0.03 | 0.00 | -0.03 | -0.02 | -0.01 | 0.02 | 0.03 | -0.00 | -0.01 | 0.00 | 0.04 | -0.01 | 0.02 | -0.05 | -0.04 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 2.22 | -3.98 | 2.22 | -3.98 | 2.32 | 1.45 |
| 2013 | 0.21 | 2.50 | -5.18 | 2.50 | -5.18 | 1.51 | 0.51 |
| 2014 | 0.17 | 0.80 | -4.65 | 0.80 | -4.65 | 0.97 | 0.01 |
| 2015 | 0.20 | 1.89 | -3.69 | 1.89 | -3.69 | -0.77 | -1.44 |
| 2016 | 0.11 | 0.66 | -3.78 | 0.66 | -3.78 | 1.90 | 0.97 |
| 2017 | 0.17 | 0.63 | -5.44 | 0.63 | -5.44 | 0.25 | -0.61 |
| 2018 | 0.25 | 0.97 | -3.87 | 0.97 | -3.87 | -0.33 | -1.01 |
| 2019 | 0.13 | 0.99 | -4.57 | 0.99 | -4.57 | 1.69 | 1.00 |
| 2020 | 0.45 | 2.26 | 0.89 | 2.26 | 0.89 | 0.41 | 0.15 |
| 2021 | -0.09 | -0.39 | -3.38 | -0.39 | -3.38 | 0.80 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.10

- Top 1% of name-days: 44% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 2.82% against 2.83%).
- Against the market: long side 1.60% a year (Sharpe 0.56), short side 1.24% (Sharpe 0.34; positive = its names lagged the market); long share 56%. Raw: long 9.48%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.27% | 0.98 | 0.40 |
| mid | 27% | 0.77% | 0.66 | 0.28 |
| high | 28% | 0.79% | 0.74 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FULT@2004-01-02 | FULT | 0.056% | 2.0% | 2454 |
| TOWN@2007-10-09 | TOWN | 0.047% | 1.7% | 1258 |
| SPSC@2010-04-22 | SPSC | -0.046% | -1.6% | 555 |
| ASBC@2004-01-02 | ASB | 0.045% | 1.6% | 2285 |
| CME@2004-01-02 | CME | -0.041% | -1.4% | 2185 |
| MORN@2005-05-03 | MORN | -0.040% | -1.4% | 2517 |
| VMW@2007-08-14 | VMW | 0.040% | 1.4% | 1488 |
| TCB@2004-01-02 |  | 0.039% | 1.4% | 1519 |
| CVI@2007-10-23 | CVI | -0.036% | -1.3% | 835 |
| VLY@2004-01-02 | VLY | 0.036% | 1.3% | 2392 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00255 | 92.6% | 0.2364% | 0.8% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00330 | 71.5% | 0.2356% | 0.8% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00364 | 47.2% | -0.1719% | -0.6% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | -0.00458 | 30.3% | -0.1385% | -0.5% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00399 | 33.8% | -0.1350% | -0.5% |  |
| 2019-03-08 | DXPE@2004-01-02 | DXPE | 0.00386 | 33.0% | 0.1273% | 0.4% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.00326 | 38.8% | 0.1263% | 0.4% |  |
| 2018-03-23 | GSM@2009-07-30 | GSM | 0.00515 | -23.7% | -0.1219% | -0.4% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00288 | 42.1% | -0.1211% | -0.4% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00300 | -38.6% | 0.1158% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.14 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **12,252**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
