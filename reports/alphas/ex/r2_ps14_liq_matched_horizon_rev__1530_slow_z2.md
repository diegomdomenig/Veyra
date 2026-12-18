# r2_ps14_liq_matched_horizon_rev__1530_slow_z2

-Z_2 ending at 15:30 only in the slowest third of slow (sharp test at 15:30).

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.08** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.74 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.07 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 16% / 4% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 2.86 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 2.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.33 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.74 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 13.3% |
| cost-model cost a year | 3.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / 0.49% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 0.79 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.74 | 0.50 |
| residual Sharpe after momentum and reversal | 0.74 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.78 |
| rank IC x 100 | 0.21 | 0.23 |
| IC t-stat | 2.86 | 2.53 |
| P&L t-stat, gross, unsmoothed | 2.33 | 1.72 |
| Sharpe, gross, best-net half-life | 0.73 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.12 |
| best-net half-life | 40 | 60 |
| style R² | 0.60 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.08 | **0.74** | 0.01 | 0.54 | 0.57 |
| unsmoothed (h0) | 0.74 | 0.35 | 0.04 | 0.34 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.29 | -0.08 | -0.14 | 0.11 | 0.14 | -0.52 | -0.47 | -0.19 | -0.26 | 0.26 | 0.32 | 0.24 | 0.24 | -0.15 | 0.60 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.60 | 0.74 | -11.01% | 12.53% | 99.5% |
| 2 | -1.74 | 1.08 | -4.59% | 7.20% | 57.1% |
| 5 | -0.92 | 1.04 | -2.38% | 4.83% | 38.3% |
| 10 | -0.48 | 1.01 | -1.18% | 3.44% | 27.3% |
| 20 | -0.18 | 0.93 | -0.44% | 2.40% | 19.1% |
| 40 | -0.08 | 0.73 | -0.19% | 1.68% | 13.3% |
| 60 | -0.08 | 0.60 | -0.20% | 1.37% | 10.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.05 | 0.07 | 0.01 | -0.09 | -0.03 | -0.01 | 0.02 | -0.06 | -0.06 | 0.02 | 0.07 | 0.02 | -0.05 | -0.03 | -0.01 | 0.06 | 0.06 | -0.00 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.78 | -3.54 | 0.96 | -8.13 | 2.38 | 1.10 |
| 2013 | 0.06 | 2.21 | -3.95 | 0.65 | -10.05 | 1.68 | 0.27 |
| 2014 | 0.08 | 0.47 | -3.99 | -0.40 | -9.04 | 0.97 | -0.38 |
| 2015 | 0.19 | 2.04 | -2.96 | 1.48 | -7.45 | -0.56 | -1.52 |
| 2016 | 0.29 | 0.67 | -3.30 | 0.91 | -5.90 | 1.92 | 0.64 |
| 2017 | 0.46 | 1.30 | -3.93 | 1.57 | -7.53 | -0.09 | -1.30 |
| 2018 | 0.26 | 1.12 | -2.96 | 1.14 | -6.79 | -0.08 | -1.05 |
| 2019 | 0.18 | 0.77 | -3.64 | 0.35 | -7.18 | 1.86 | 0.82 |
| 2020 | 0.35 | 2.20 | 1.03 | 1.70 | -0.56 | 0.70 | 0.34 |
| 2021 | -0.01 | -0.42 | -3.12 | -0.87 | -6.25 | 0.52 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.08

- Top 1% of name-days: 69% of the gross P&L (16% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.84% against 2.86%).
- Against the market: long side 1.71% a year (Sharpe 0.60), short side 1.15% (Sharpe 0.32; positive = its names lagged the market); long share 60%. Raw: long 9.59%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.32% | 0.99 | 0.40 |
| mid | 22% | 0.63% | 0.54 | 0.28 |
| high | 32% | 0.91% | 0.82 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPSC@2010-04-22 | SPSC | -0.051% | -1.8% | 1274 |
| MORN@2005-05-03 | MORN | -0.048% | -1.7% | 2517 |
| CVI@2007-10-23 | CVI | -0.045% | -1.6% | 2011 |
| ASBC@2004-01-02 | ASB | 0.039% | 1.4% | 2517 |
| ORI@2004-01-02 | ORI | 0.039% | 1.4% | 2517 |
| ROLL@2005-08-10 | ROLL | 0.039% | 1.4% | 2517 |
| CEY@2004-01-02 | FIS | 0.039% | 1.3% | 2517 |
| TDS@2004-01-02 | TDS | 0.038% | 1.3% | 2517 |
| HNI@2004-01-02 | HNI | 0.038% | 1.3% | 2517 |
| KAMNA@2004-01-02 | KAMN | 0.038% | 1.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00444 | 71.5% | 0.3170% | 1.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00230 | 92.6% | 0.2131% | 0.7% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00450 | 47.2% | -0.2125% | -0.7% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00554 | 33.8% | -0.1872% | -0.7% |  |
| 2014-06-03 | ENSG@2007-11-09 | ENSG | -0.00410 | -37.9% | 0.1552% | 0.5% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00349 | 42.1% | -0.1470% | -0.5% |  |
| 2016-11-08 | LEAF@2013-10-16 | OMF | 0.00349 | -38.7% | -0.1352% | -0.5% |  |
| 2018-03-23 | GSM@2009-07-30 | GSM | 0.00532 | -23.7% | -0.1259% | -0.4% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | -0.00411 | 30.3% | -0.1245% | -0.4% |  |
| 2017-12-01 | EGBN@2004-01-02 | EGBN | 0.00503 | -24.5% | -0.1232% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 27% of the gross P&L (11% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.72% against 1.77%).
- Against the market: long side 0.95% a year (Sharpe 0.33), short side 0.82% (Sharpe 0.23; positive = its names lagged the market); long share 54%. Raw: long 8.84%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 1.39% | 1.07 | 0.40 |
| mid | 6% | 0.10% | 0.08 | 0.28 |
| high | 16% | 0.28% | 0.27 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BANR@2004-01-02 | BANR | 0.056% | 3.1% | 2165 |
| HNI@2004-01-02 | HNI | 0.054% | 3.0% | 1865 |
| FFBC@2004-01-02 | FFBC | 0.049% | 2.8% | 2517 |
| ROP@2004-01-02 | ROP | 0.046% | 2.6% | 2478 |
| MORN@2005-05-03 | MORN | -0.046% | -2.6% | 2517 |
| OTTR@2004-01-02 | OTTR | 0.045% | 2.6% | 2517 |
| TCB@2004-01-02 |  | 0.045% | 2.5% | 1519 |
| ROLL@2005-08-10 | ROLL | 0.043% | 2.4% | 2206 |
| SPSC@2010-04-22 | SPSC | -0.041% | -2.3% | 555 |
| CPK@2004-01-02 | CPK | 0.039% | 2.2% | 1380 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00386 | 92.6% | 0.3575% | 2.0% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00332 | 71.5% | 0.2375% | 1.3% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00276 | 62.9% | 0.1739% | 1.0% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00341 | 47.2% | -0.1611% | -0.9% |  |
| 2018-03-23 | GSM@2009-07-30 | GSM | 0.00630 | -23.7% | -0.1490% | -0.8% |  |
| 2016-11-08 | LEAF@2013-10-16 | OMF | 0.00379 | -38.7% | -0.1466% | -0.8% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00411 | 33.8% | -0.1390% | -0.8% |  |
| 2017-08-04 | EFII@2004-01-02 | EFII | 0.00285 | -45.3% | -0.1291% | -0.7% |  |
| 2020-03-19 | CWK@2018-08-02 | CWK | 0.00432 | 29.4% | 0.1271% | 0.7% |  |
| 2015-03-04 | BV@2012-02-24 | BV | 0.00412 | -29.4% | -0.1213% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.17 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **11,258**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
