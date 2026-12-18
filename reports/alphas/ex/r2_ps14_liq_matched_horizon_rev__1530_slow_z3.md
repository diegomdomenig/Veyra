# r2_ps14_liq_matched_horizon_rev__1530_slow_z3

-Z_3 ending at 15:30 only in the slowest third.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.16** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.89 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.16 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 16% / 2% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 2.90 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 2.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.87 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.16 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 11.1% |
| cost-model cost a year | 2.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / 0.46% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 0.90 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.98 | 0.77 |
| residual Sharpe after momentum and reversal | 0.89 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 1.16 | 0.90 |
| rank IC x 100 | 0.22 | 0.24 |
| IC t-stat | 2.90 | 2.58 |
| P&L t-stat, gross, unsmoothed | 2.87 | 2.39 |
| Sharpe, gross, best-net half-life | 0.72 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.19 |
| best-net half-life | 40 | 40 |
| style R² | 0.60 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.16 | **0.89** | -0.00 | 0.56 | 0.63 |
| unsmoothed (h0) | 0.98 | 0.62 | 0.02 | 0.43 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.28 | -0.09 | -0.14 | 0.11 | 0.13 | -0.54 | -0.44 | -0.20 | -0.26 | 0.27 | 0.33 | 0.25 | 0.25 | -0.16 | 0.60 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.12 | 0.98 | -8.07% | 10.36% | 82.2% |
| 2 | -1.16 | 1.16 | -3.03% | 5.82% | 46.2% |
| 5 | -0.58 | 1.07 | -1.48% | 3.96% | 31.4% |
| 10 | -0.23 | 1.02 | -0.56% | 2.84% | 22.5% |
| 20 | -0.01 | 0.93 | -0.03% | 2.00% | 15.8% |
| 40 | 0.03 | 0.72 | 0.07% | 1.40% | 11.1% |
| 60 | 0.00 | 0.58 | 0.01% | 1.15% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.08 | 0.03 | -0.02 | -0.03 | 0.00 | -0.00 | -0.02 | -0.07 | -0.02 | 0.04 | 0.07 | 0.04 | -0.07 | 0.03 | 0.02 | 0.06 | -0.01 | -0.01 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 2.00 | -2.43 | 1.81 | -6.00 | 2.34 | 1.27 |
| 2013 | 0.05 | 2.45 | -2.81 | 0.75 | -8.56 | 1.67 | 0.45 |
| 2014 | 0.29 | 0.82 | -2.90 | 0.64 | -6.04 | 0.98 | -0.17 |
| 2015 | 0.23 | 1.91 | -2.18 | 1.62 | -5.91 | -0.62 | -1.42 |
| 2016 | 0.20 | 0.42 | -2.91 | 0.56 | -5.15 | 1.80 | 0.71 |
| 2017 | 0.37 | 1.19 | -3.10 | 1.63 | -6.01 | 0.05 | -0.99 |
| 2018 | 0.16 | 0.95 | -2.43 | 0.72 | -5.51 | -0.21 | -1.03 |
| 2019 | 0.21 | 1.15 | -2.61 | 0.91 | -5.70 | 1.89 | 1.03 |
| 2020 | 0.66 | 2.33 | 1.37 | 2.38 | 0.69 | 0.65 | 0.33 |
| 2021 | -0.23 | -0.14 | -2.33 | -0.96 | -5.10 | 0.64 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.16

- Top 1% of name-days: 64% of the gross P&L (16% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 3.03% against 3.04%).
- Against the market: long side 1.85% a year (Sharpe 0.65), short side 1.20% (Sharpe 0.33; positive = its names lagged the market); long share 61%. Raw: long 9.73%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 1.25% | 0.97 | 0.40 |
| mid | 25% | 0.77% | 0.67 | 0.28 |
| high | 33% | 1.02% | 0.92 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVI@2007-10-23 | CVI | -0.054% | -1.8% | 2014 |
| ASBC@2004-01-02 | ASB | 0.052% | 1.7% | 2517 |
| SPSC@2010-04-22 | SPSC | -0.044% | -1.5% | 1274 |
| MORN@2005-05-03 | MORN | -0.041% | -1.3% | 2517 |
| CEY@2004-01-02 | FIS | 0.041% | 1.3% | 2517 |
| USM@2004-01-02 | USM | 0.039% | 1.3% | 2517 |
| COKE@2004-01-02 | COKE | -0.038% | -1.3% | 1234 |
| TDS@2004-01-02 | TDS | 0.038% | 1.3% | 2517 |
| MSA@2004-01-02 | MSA | 0.037% | 1.2% | 2517 |
| FULT@2004-01-02 | FULT | 0.037% | 1.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00365 | 71.5% | 0.2606% | 0.9% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00397 | 47.2% | -0.1877% | -0.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00189 | 92.6% | 0.1748% | 0.6% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00470 | 33.8% | -0.1589% | -0.5% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00352 | 42.1% | -0.1483% | -0.5% |  |
| 2014-06-03 | ENSG@2007-11-09 | ENSG | -0.00386 | -37.9% | 0.1460% | 0.5% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | -0.00274 | 51.2% | -0.1404% | -0.5% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | -0.00433 | 30.3% | -0.1313% | -0.4% |  |
| 2019-10-01 | AMTD@2004-01-02 | AMTD | 0.00503 | -25.8% | -0.1296% | -0.4% |  |
| 2019-03-08 | DXPE@2004-01-02 | DXPE | 0.00390 | 33.0% | 0.1287% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.98

- Top 1% of name-days: 46% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.52% against 2.55%).
- Against the market: long side 1.44% a year (Sharpe 0.49), short side 1.11% (Sharpe 0.31; positive = its names lagged the market); long share 56%. Raw: long 9.32%, short -6.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 1.86% | 1.39 | 0.40 |
| mid | 8% | 0.21% | 0.17 | 0.28 |
| high | 19% | 0.48% | 0.45 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HNI@2004-01-02 | HNI | 0.049% | 1.9% | 1865 |
| MORN@2005-05-03 | MORN | -0.048% | -1.9% | 2517 |
| OTTR@2004-01-02 | OTTR | 0.047% | 1.8% | 2517 |
| SPSC@2010-04-22 | SPSC | -0.043% | -1.7% | 555 |
| ROP@2004-01-02 | ROP | 0.043% | 1.7% | 2478 |
| TDS@2004-01-02 | TDS | 0.043% | 1.7% | 730 |
| CPK@2004-01-02 | CPK | 0.042% | 1.7% | 1380 |
| ROLL@2005-08-10 | ROLL | 0.042% | 1.6% | 2206 |
| JJSF@2004-01-02 | JJSF | 0.041% | 1.6% | 2197 |
| NSC@2004-01-02 | NSC | 0.041% | 1.6% | 2364 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00354 | 92.6% | 0.3281% | 1.3% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00393 | 47.2% | -0.1856% | -0.7% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00446 | 33.8% | -0.1507% | -0.6% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00204 | 71.5% | 0.1459% | 0.6% |  |
| 2014-06-03 | ENSG@2007-11-09 | ENSG | -0.00384 | -37.9% | 0.1454% | 0.6% |  |
| 2016-11-08 | LEAF@2013-10-16 | OMF | 0.00357 | -38.7% | -0.1380% | -0.5% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.00353 | 38.8% | 0.1370% | 0.5% |  |
| 2018-03-23 | GSM@2009-07-30 | GSM | 0.00531 | -23.7% | -0.1255% | -0.5% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00315 | -38.6% | 0.1218% | 0.5% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | -0.00396 | 30.3% | -0.1200% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.16 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **12,224**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
