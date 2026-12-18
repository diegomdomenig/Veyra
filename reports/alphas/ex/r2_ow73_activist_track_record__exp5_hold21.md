# r2_ow73_activist_track_record__exp5_hold21

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; n >= 5, v, HOLD 21.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.28 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.20 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 254% / 54% / 73% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 0.95 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.45 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 8.0% |
| cost-model cost a year | 7.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.38% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.39.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.30 |
| best-gross half-life | 2 | 40 |
| Sharpe, gross, unsmoothed | 0.14 | 0.10 |
| residual Sharpe after momentum and reversal | 0.28 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.30 |
| rank IC x 100 | 0.26 | 0.13 |
| IC t-stat | 0.95 | 0.69 |
| P&L t-stat, gross, unsmoothed | 0.45 | 0.31 |
| Sharpe, gross, best-net half-life | 0.18 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.22 |
| best-net half-life | 2 | 40 |
| style R² | 0.03 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.18 | **0.28** | -0.12 | -0.18 | 0.01 |
| unsmoothed (h0) | 0.14 | 0.26 | -0.11 | -0.24 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.04 | -0.13 | 0.08 | 0.00 | -0.04 | -0.08 | 0.10 | -0.04 | 0.07 | 0.04 | 0.03 | 0.06 | 0.02 | -0.07 | 0.03 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.14 | -0.22% | 1.14% | 9.1% |
| 2 | 0.02 | 0.18 | 0.16% | 1.01% | 8.0% |
| 5 | -0.04 | 0.10 | -0.27% | 0.89% | 7.0% |
| 10 | -0.09 | 0.04 | -0.70% | 0.78% | 6.2% |
| 20 | -0.01 | 0.12 | -0.07% | 0.62% | 5.0% |
| 40 | 0.01 | 0.14 | 0.08% | 0.50% | 4.0% |
| 60 | -0.17 | -0.03 | -0.83% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.07 | -0.03 | 0.04 | 0.02 | -0.11 | -0.15 | -0.25 | -0.14 | -0.04 | -0.02 | -0.12 | -0.15 | -0.20 | -0.09 | 0.05 | 0.10 | 0.05 | 0.01 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.00 | 1.42 | 1.32 | 1.24 | 1.13 | 1.42 | 1.32 |
| 2013 | -0.44 | -0.99 | -1.23 | -0.63 | -0.91 | -0.99 | -1.23 |
| 2014 | -0.38 | -2.10 | -2.32 | -1.92 | -2.24 | -2.10 | -2.32 |
| 2015 | 1.02 | -0.24 | -0.48 | 0.30 | 0.05 | -0.24 | -0.48 |
| 2016 | 0.08 | 1.21 | 1.09 | 0.91 | 0.79 | 1.21 | 1.09 |
| 2017 | -0.32 | 2.14 | 1.94 | 2.05 | 1.82 | 2.14 | 1.94 |
| 2018 | -0.26 | 0.18 | -0.05 | -0.01 | -0.23 | 0.18 | -0.05 |
| 2019 | 1.79 | 0.91 | 0.77 | 0.38 | 0.19 | 0.91 | 0.77 |
| 2020 | 0.68 | -2.17 | -2.27 | -2.10 | -2.23 | -2.17 | -2.27 |
| 2021 | 2.41 | 1.84 | 1.72 | 1.58 | 1.45 | 1.84 | 1.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.18

- Top 1% of name-days: 254% of the gross P&L (54% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 1.48% against 1.33%).
- Against the market: long side 1.01% a year (Sharpe 0.13), short side 0.38% (Sharpe 0.11; positive = its names lagged the market); long share 72%. Raw: long 5.92%, short -4.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.09% | 0.03 | 0.16 |
| mid | 100% | 1.33% | 0.23 | 0.22 |
| high | -7% | -0.09% | -0.02 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -1.879% | -141.1% | 1618 |
| GDI@2004-01-02 |  | 0.875% | 65.7% | 228 |
| MTW@2004-01-02 | MTW | -0.770% | -57.8% | 1549 |
| CLDR@2017-04-28 |  | 0.658% | 49.4% | 526 |
| TEN@2004-01-02 | TEN | -0.648% | -48.7% | 1442 |
| TQNT@2004-01-02 |  | 0.591% | 44.4% | 421 |
| BHE@2004-01-02 | BHE | 0.584% | 43.8% | 1618 |
| DK@2006-05-04 | DK | 0.541% | 40.6% | 1618 |
| CVI@2007-10-23 | CVI | 0.527% | 39.6% | 1618 |
| BLOX@2012-04-20 |  | 0.492% | 36.9% | 668 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.28425 | 24.4% | 6.9252% | 52.1% |  |
| 2012-07-27 | GDI@2004-01-02 | GDI | 0.45034 | 10.1% | 4.5605% | 34.3% |  |
| 2014-07-31 | MTW@2004-01-02 | MTW | 0.33940 | -13.3% | -4.5195% | -34.0% |  |
| 2020-03-12 | PDX@2004-01-02 | MD | 0.30896 | -13.3% | -4.1077% | -30.9% |  |
| 2012-07-16 | GDI@2004-01-02 | GDI | 0.44475 | -8.6% | -3.8425% | -28.9% |  |
| 2020-04-17 | DK@2006-05-04 | DK | 0.15861 | 23.5% | 3.7348% | 28.1% |  |
| 2012-07-20 | GDI@2004-01-02 | GDI | 0.48337 | 7.7% | 3.7160% | 27.9% |  |
| 2020-03-18 | PDX@2004-01-02 | MD | 0.16647 | -22.2% | -3.6939% | -27.8% |  |
| 2021-01-06 | ACM@2007-05-10 | ACM | 0.35842 | 9.2% | 3.2908% | 24.7% |  |
| 2016-05-09 | DEPO@2004-01-02 | DEPO | 0.19913 | 15.1% | 3.0044% | 22.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: 243% of the gross P&L (54% of the absolute contributions); top 10 names: -60%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 1.18% against 1.07%).
- Against the market: long side -0.39% a year (Sharpe -0.05), short side 1.53% (Sharpe 0.46; positive = its names lagged the market); long share -35%. Raw: long 4.52%, short -3.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.20% | 0.06 | 0.15 |
| mid | 37% | 0.39% | 0.07 | 0.20 |
| high | 45% | 0.48% | 0.11 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -2.099% | -196.0% | 1442 |
| GDI@2004-01-02 |  | 0.690% | 64.5% | 204 |
| TQNT@2004-01-02 |  | 0.680% | 63.5% | 376 |
| PRSP@2018-06-01 | PRSP | -0.648% | -60.6% | 276 |
| TEN@2004-01-02 | TEN | -0.625% | -58.3% | 1294 |
| BLOX@2012-04-20 |  | 0.576% | 53.8% | 606 |
| MTW@2004-01-02 | MTW | -0.562% | -52.5% | 1381 |
| BHE@2004-01-02 | BHE | 0.536% | 50.1% | 1442 |
| CVI@2007-10-23 | CVI | 0.430% | 40.2% | 1442 |
| PRXL@2004-01-02 | PRXL | 0.385% | 35.9% | 900 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.33425 | 24.4% | 8.1434% | 76.1% |  |
| 2020-03-12 | PDX@2004-01-02 | MD | 0.34786 | -13.3% | -4.6249% | -43.2% |  |
| 2012-07-27 | GDI@2004-01-02 | GDI | 0.45036 | 10.1% | 4.5606% | 42.6% |  |
| 2020-02-20 | PDX@2004-01-02 | MD | 0.19395 | -21.2% | -4.1065% | -38.4% |  |
| 2020-04-17 | DK@2006-05-04 | DK | 0.16514 | 23.5% | 3.8884% | 36.4% |  |
| 2012-07-16 | GDI@2004-01-02 | GDI | 0.44481 | -8.6% | -3.8430% | -35.9% |  |
| 2012-07-20 | GDI@2004-01-02 | GDI | 0.48349 | 7.7% | 3.7169% | 34.8% |  |
| 2020-03-09 | PDX@2004-01-02 | MD | 0.33885 | -10.9% | -3.6993% | -34.6% |  |
| 2018-06-21 | WSPI@2005-11-02 | WEB | 0.31903 | 11.4% | 3.6441% | 34.1% |  |
| 2020-03-13 | OXY@2004-01-02 | OXY | 0.16327 | 19.9% | 3.2544% | 30.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.38 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **65,438**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
