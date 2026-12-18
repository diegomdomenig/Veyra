# r2_fs77_cfo_reclass_up__q_up_t10

Interim upward leg, threshold 0.1% of assets.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.12 / 1.07 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.11 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -92% / 41% / -15% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0057 / -1.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.33 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.89 |
| Sharpe, net, traded one session later | 0.90 |
| Sharpe, net of the cost model ($100M) | 0.64 |
| annual return, net of 5 bps | 2.26% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 2.54% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 1.15 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.07 | 1.10 |
| residual Sharpe after momentum and reversal | 1.12 | 1.16 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 1.15 |
| rank IC x 100 | 0.28 | 0.26 |
| IC t-stat | 1.84 | 2.05 |
| P&L t-stat, gross, unsmoothed | 3.33 | 3.43 |
| Sharpe, gross, best-net half-life | 1.11 | 1.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.90 | 0.96 |
| best-net half-life | 10 | 2 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.11 | **1.12** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.07 | 1.07 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.07 | 0.06 | -0.04 | 0.04 | -0.00 | 0.03 | 0.05 | 0.06 | 0.04 | -0.05 | -0.06 | -0.02 | -0.10 | 0.02 | 0.02 | 0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.83 | 1.07 | 2.08% | 0.37% | 3.0% |
| 2 | 0.89 | 1.11 | 2.25% | 0.32% | 2.6% |
| 5 | 0.88 | 1.10 | 2.23% | 0.31% | 2.4% |
| 10 | 0.90 | 1.11 | 2.26% | 0.30% | 2.4% |
| 20 | 0.88 | 1.08 | 2.19% | 0.29% | 2.3% |
| 40 | 0.80 | 1.01 | 1.95% | 0.28% | 2.2% |
| 60 | 0.72 | 0.93 | 1.72% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.27 | 0.25 | 0.24 | 0.29 | 0.31 | 0.31 | 0.32 | 0.33 | 0.35 | 0.35 | 0.35 | 0.32 | 0.31 | 0.30 | 0.31 | 0.34 | 0.33 | 0.36 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 0.25 | 0.01 | 0.21 | -0.07 | 0.12 | -0.11 |
| 2013 | 0.02 | 3.68 | 3.41 | 3.63 | 3.34 | 3.76 | 3.51 |
| 2014 | 0.07 | 0.78 | 0.47 | 0.79 | 0.45 | 0.74 | 0.44 |
| 2015 | 0.87 | 1.61 | 1.35 | 1.68 | 1.40 | 1.54 | 1.29 |
| 2016 | 0.36 | 1.06 | 0.79 | 1.08 | 0.78 | 1.16 | 0.90 |
| 2017 | 1.24 | 0.35 | 0.00 | 0.45 | 0.07 | 0.64 | 0.30 |
| 2018 | 0.69 | 0.10 | -0.07 | -0.14 | -0.32 | -0.09 | -0.26 |
| 2019 | -0.11 | 1.45 | 1.31 | 1.36 | 1.20 | 1.45 | 1.32 |
| 2020 | -0.46 | -0.25 | -0.45 | -0.30 | -0.52 | -0.27 | -0.46 |
| 2021 | -0.07 | 2.53 | 2.34 | 2.44 | 2.23 | 2.63 | 2.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.11

- Top 1% of name-days: -92% of the gross P&L (41% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 2.72% against 2.80%).
- Against the market: long side 0.19% a year (Sharpe 0.16), short side 2.63% (Sharpe 0.99; positive = its names lagged the market); long share 7%. Raw: long 8.26%, short -5.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 1.89% | 1.00 | 0.29 |
| mid | 25% | 0.71% | 0.41 | 0.29 |
| high | 7% | 0.20% | 0.14 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.457% | 16.3% | 1706 |
| CATS@2017-04-26 | OTRK | 0.279% | 10.0% | 315 |
| RUN@2015-08-05 | RUN | -0.268% | -9.6% | 1077 |
| PZZA@2004-01-02 | PZZA | -0.243% | -8.7% | 2294 |
| CBG@2004-06-10 | CBRE | -0.187% | -6.7% | 2294 |
| GS@2004-01-02 | GS | -0.169% | -6.0% | 2294 |
| BCEI@2011-12-15 |  | 0.168% | 6.0% | 1347 |
| DVN@2004-01-02 | DVN | -0.167% | -6.0% | 2294 |
| REGN@2004-01-02 | REGN | -0.156% | -5.6% | 2294 |
| TTD@2016-09-21 | TTD | -0.147% | -5.3% | 847 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-10 | PAY@2005-04-29 | PAY | -0.02796 | 51.9% | -1.4503% | -5.2% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.02058 | -44.5% | 0.9162% | 3.3% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.03697 | -24.7% | 0.9135% | 3.3% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01762 | 46.3% | -0.8167% | -2.9% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02414 | -33.7% | 0.8135% | 2.9% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.01877 | 38.8% | -0.7277% | -2.6% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.01944 | -37.4% | 0.7269% | 2.6% |  |
| 2019-08-05 | UNT@2004-01-02 | UNT | -0.03705 | -19.4% | 0.7206% | 2.6% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.03024 | -23.2% | 0.7025% | 2.5% |  |
| 2021-05-10 | TTD@2016-09-21 | TTD | -0.02399 | -26.0% | 0.6232% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.07

- Top 1% of name-days: -102% of the gross P&L (41% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.61% against 2.68%).
- Against the market: long side 0.20% a year (Sharpe 0.18), short side 2.50% (Sharpe 0.94; positive = its names lagged the market); long share 7%. Raw: long 8.29%, short -5.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 1.85% | 0.99 | 0.29 |
| mid | 25% | 0.67% | 0.39 | 0.29 |
| high | 6% | 0.16% | 0.11 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.440% | 16.4% | 1702 |
| CATS@2017-04-26 | OTRK | 0.287% | 10.7% | 315 |
| RUN@2015-08-05 | RUN | -0.261% | -9.8% | 1073 |
| PZZA@2004-01-02 | PZZA | -0.256% | -9.5% | 2290 |
| CBG@2004-06-10 | CBRE | -0.192% | -7.2% | 2290 |
| GS@2004-01-02 | GS | -0.180% | -6.7% | 2290 |
| TTD@2016-09-21 | TTD | -0.168% | -6.3% | 843 |
| DVN@2004-01-02 | DVN | -0.162% | -6.0% | 2290 |
| REGN@2004-01-02 | REGN | -0.155% | -5.8% | 2290 |
| BCEI@2011-12-15 |  | 0.154% | 5.8% | 1347 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-10 | PAY@2005-04-29 | PAY | -0.02883 | 51.9% | -1.4952% | -5.6% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.02069 | -44.5% | 0.9211% | 3.4% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.03471 | -24.7% | 0.8577% | 3.2% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01764 | 46.3% | -0.8175% | -3.1% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02293 | -33.7% | 0.7729% | 2.9% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.01943 | -37.4% | 0.7267% | 2.7% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.01872 | 38.8% | -0.7255% | -2.7% |  |
| 2019-08-05 | UNT@2004-01-02 | UNT | -0.03670 | -19.4% | 0.7137% | 2.7% |  |
| 2020-11-06 | TTD@2016-09-21 | TTD | -0.02311 | 26.6% | -0.6142% | -2.3% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.01881 | -31.0% | 0.5838% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.18 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **32,720**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
