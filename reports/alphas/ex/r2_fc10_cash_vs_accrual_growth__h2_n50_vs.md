# r2_fc10_cash_vs_accrual_growth__h2_n50_vs

__h2_n50 sized by inverse volatility.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.75** |
| Sharpe, gross, unsmoothed | 1.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.75 / 1.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.76 / 1.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 12% / 16% |
| rank IC (1 session ahead), mean | 0.0255 |
| IC information ratio, annualised | 5.44 |
| IC t-stat (Newey-West, 10 lags) | 7.51 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0254 / 7.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.12 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.14 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / -0.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.75 | 1.67 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.75 | 1.67 |
| residual Sharpe after momentum and reversal | 1.75 | 1.68 |
| Sharpe, gross, returns clipped at ±30% | 1.76 | 1.68 |
| rank IC x 100 | 2.55 | 2.42 |
| IC t-stat | 7.51 | 7.03 |
| P&L t-stat, gross, unsmoothed | 5.12 | 5.11 |
| Sharpe, gross, best-net half-life | 0.79 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.15 |
| best-net half-life | 40 | 40 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.75 | **1.75** | 0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.75 | 1.75 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | 0.01 | 0.02 | -0.04 | -0.05 | 0.13 | 0.07 | 0.02 | 0.02 | -0.02 | -0.03 | 0.00 | -0.05 | 0.06 | 0.03 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.14 | 1.75 | -1.45% | 3.63% | 28.8% |
| 2 | -0.78 | 1.39 | -0.89% | 2.39% | 19.0% |
| 5 | -0.66 | 1.23 | -0.84% | 2.30% | 18.3% |
| 10 | -1.09 | 0.95 | -1.33% | 2.34% | 18.6% |
| 20 | -0.72 | 1.22 | -0.89% | 2.19% | 17.4% |
| 40 | 0.16 | 0.79 | 0.21% | 0.54% | 4.3% |
| 60 | 0.13 | 0.74 | 0.16% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 2.55 | 1.10 | 0.45 | 0.31 | 0.55 | 0.07 | 0.05 | 0.17 | 0.50 | 1.08 | 0.66 | -0.07 | 0.09 | 0.05 | 0.28 | 0.51 | 0.02 | 0.24 | -0.12 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.30 | 1.22 | -2.30 | 1.22 | -2.30 | 1.32 | 0.64 |
| 2013 | 2.36 | 2.89 | -0.48 | 2.89 | -0.48 | 0.86 | 0.00 |
| 2014 | 1.89 | 1.76 | -2.25 | 1.76 | -2.25 | 1.46 | 0.65 |
| 2015 | 3.42 | 3.15 | 0.38 | 3.15 | 0.38 | 2.99 | 2.23 |
| 2016 | 3.46 | 1.44 | -0.85 | 1.44 | -0.85 | 0.55 | -0.15 |
| 2017 | 5.74 | 3.41 | 0.55 | 3.41 | 0.55 | 0.80 | 0.16 |
| 2018 | 3.37 | 2.22 | -0.94 | 2.22 | -0.94 | 1.34 | 0.65 |
| 2019 | 1.34 | 1.04 | -2.24 | 1.04 | -2.24 | 0.56 | -0.02 |
| 2020 | -0.02 | -0.18 | -2.18 | -0.18 | -2.18 | -2.00 | -2.48 |
| 2021 | 2.38 | 1.52 | -1.60 | 1.52 | -1.60 | 2.17 | 1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.75

- Top 1% of name-days: 1% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 1.76 (return a year 2.25% against 2.24%).
- Against the market: long side 1.54% a year (Sharpe 1.20), short side 0.70% (Sharpe 0.58; positive = its names lagged the market); long share 69%. Raw: long 2.07%, short 0.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 1.21% | 1.45 | 0.06 |
| mid | 14% | 0.30% | 0.39 | 0.07 |
| high | 32% | 0.72% | 0.82 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MXIM@2004-01-02 | MXIM | 0.099% | 4.4% | 29 |
| ACXM@2004-01-02 | RAMP | -0.063% | -2.8% | 55 |
| OLG@2004-01-02 | BRS | 0.061% | 2.7% | 26 |
| ENTA@2013-03-21 | ENTA | 0.059% | 2.6% | 38 |
| BIIB@2004-01-02 | BIIB | 0.059% | 2.6% | 46 |
| VRSN@2004-01-02 | VRSN | 0.056% | 2.5% | 74 |
| DBD@2004-01-02 | DBD | 0.046% | 2.0% | 54 |
| CCMP@2004-01-02 | CCMP | 0.045% | 2.0% | 54 |
| LRCX@2004-01-02 | LRCX | 0.043% | 1.9% | 35 |
| FTK@2005-07-27 | FTK | -0.042% | -1.9% | 25 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-28 | MXIM@2004-01-02 | MXIM | 0.08885 | 9.3% | 0.8227% | 3.7% |  |
| 2016-04-28 | FE@2004-01-02 | FE | 0.04186 | -9.9% | -0.4157% | -1.9% |  |
| 2015-10-26 | ATHN@2007-09-20 | ATHN | -0.04894 | -8.3% | 0.4083% | 1.8% |  |
| 2016-02-16 | VSAT@2004-01-02 | VSAT | -0.03303 | 11.8% | -0.3893% | -1.7% |  |
| 2013-04-30 | OIS@2004-01-02 | OIS | 0.01971 | 16.7% | 0.3301% | 1.5% |  |
| 2014-04-29 | ORB@2004-01-02 | ORB | 0.01952 | 16.5% | 0.3224% | 1.4% |  |
| 2015-02-03 | GY@2004-01-02 | GY | 0.07155 | 4.4% | 0.3166% | 1.4% |  |
| 2017-02-08 | EBAY@2004-01-02 | EBAY | -0.11467 | 2.5% | -0.2900% | -1.3% |  |
| 2020-04-30 | OMC@2004-01-02 | OMC | -0.04094 | -7.1% | 0.2889% | 1.3% |  |
| 2020-04-30 | LRCX@2004-01-02 | LRCX | -0.03257 | -8.8% | 0.2874% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 4.68 | 2.03 | 1.88 |

## Trials

Trials in this window, every evaluation counted: **50,262**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
