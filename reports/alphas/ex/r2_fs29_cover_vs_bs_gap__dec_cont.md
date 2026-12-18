# r2_fs29_cover_vs_bs_gap__dec_cont

Decrease leg where the count also fell more than 0.1% inside the quarter (continuing buybacks); 1 / 0 for other filers.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.96 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.82 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 193% / 28% / 70% |
| rank IC (1 session ahead), mean | -0.0052 |
| IC information ratio, annualised | -0.91 |
| IC t-stat (Newey-West, 10 lags) | -3.07 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0044 / 1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.62 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.70% / -0.61% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.71 |
| residual Sharpe after momentum and reversal | 0.96 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.73 |
| rank IC x 100 | -0.52 | -0.19 |
| IC t-stat | -3.07 | -1.21 |
| P&L t-stat, gross, unsmoothed | 2.62 | 2.19 |
| Sharpe, gross, best-net half-life | 0.52 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.19 |
| best-net half-life | 20 | 20 |
| style R² | 0.25 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.96** | -0.15 | -0.01 | 0.05 |
| unsmoothed (h0) | 0.84 | 0.96 | -0.15 | -0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.06 | -0.18 | 0.03 | -0.04 | 0.03 | -0.35 | -0.00 | -0.28 | 0.04 | 0.25 | 0.30 | 0.32 | 0.27 | -0.23 | 0.25 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.84 | 0.09% | 2.16% | 17.1% |
| 2 | -0.13 | 0.61 | -0.37% | 1.84% | 14.6% |
| 5 | 0.01 | 0.68 | 0.03% | 1.52% | 12.1% |
| 10 | 0.10 | 0.64 | 0.23% | 0.97% | 7.7% |
| 20 | 0.22 | 0.52 | 0.45% | 0.40% | 3.2% |
| 40 | 0.09 | 0.38 | 0.17% | 0.34% | 2.7% |
| 60 | 0.00 | 0.29 | 0.01% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.52 | -0.46 | -0.51 | -0.57 | -0.66 | -0.59 | -0.52 | -0.46 | -0.51 | -0.53 | -0.58 | -0.56 | -0.59 | -0.66 | -0.72 | -0.70 | -0.68 | -0.70 | -0.71 | -0.73 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.81 | 0.38 | -0.34 | 0.38 | -0.34 | 0.47 | 0.12 |
| 2013 | -0.43 | 1.16 | 0.21 | 1.16 | 0.21 | 0.90 | 0.52 |
| 2014 | -0.91 | 0.57 | -0.41 | 0.57 | -0.41 | -0.23 | -0.62 |
| 2015 | -0.68 | 1.67 | 0.82 | 1.67 | 0.82 | 0.61 | 0.33 |
| 2016 | 0.09 | 1.63 | 0.71 | 1.63 | 0.71 | 2.58 | 2.26 |
| 2017 | -0.15 | 0.92 | -0.03 | 0.92 | -0.03 | 0.26 | -0.10 |
| 2018 | -0.48 | -0.65 | -1.55 | -0.65 | -1.55 | -0.38 | -0.74 |
| 2019 | -1.09 | -0.72 | -1.65 | -0.72 | -1.65 | 0.05 | -0.21 |
| 2020 | 0.82 | 1.45 | 0.87 | 1.45 | 0.87 | -0.51 | -0.78 |
| 2021 | -1.50 | 1.59 | 0.83 | 1.59 | 0.83 | 1.60 | 1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: 193% of the gross P&L (28% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.42% against 2.49%).
- Against the market: long side 2.17% a year (Sharpe 0.63), short side 0.30% (Sharpe 0.14; positive = its names lagged the market); long share 88%. Raw: long 10.02%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.22% | 0.12 | 0.27 |
| mid | 16% | 0.41% | 0.20 | 0.32 |
| high | 75% | 1.86% | 0.95 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGO@2004-04-23 | AGO | 0.358% | 14.4% | 1682 |
| GME@2004-01-02 | GME | 0.236% | 9.5% | 1493 |
| KMX@2004-01-02 | KMX | 0.222% | 8.9% | 1580 |
| BBY@2004-01-02 | BBY | 0.213% | 8.5% | 1613 |
| LOW@2004-01-02 | LOW | 0.190% | 7.6% | 1626 |
| DVA@2004-01-02 | DVA | 0.178% | 7.1% | 1685 |
| FFIV@2004-01-02 | FFIV | 0.173% | 6.9% | 1685 |
| KFY@2004-01-02 | KFY | 0.171% | 6.9% | 1668 |
| ZUMZ@2005-05-06 | ZUMZ | 0.166% | 6.7% | 1669 |
| RGS@2004-01-02 | RGS | -0.161% | -6.5% | 1318 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-02 | AGO@2004-04-23 | AGO | 0.13232 | 16.4% | 2.1712% | 8.7% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | 0.13906 | 12.4% | 1.7243% | 6.9% |  |
| 2020-01-31 | PLCE@2004-01-02 | PLCE | 0.20757 | -5.5% | -1.1501% | -4.6% |  |
| 2020-10-26 | JBL@2004-01-02 | JBL | 0.23827 | -4.5% | -1.0733% | -4.3% |  |
| 2012-10-26 | DV@2004-01-02 | DV | 0.04302 | 24.9% | 1.0723% | 4.3% |  |
| 2020-10-05 | AGO@2004-04-23 | AGO | 0.12982 | 8.1% | 1.0573% | 4.2% |  |
| 2020-07-29 | WRLD@2004-01-02 | WRLD | 0.21353 | 4.1% | 0.8660% | 3.5% |  |
| 2020-07-30 | WRLD@2004-01-02 | WRLD | 0.11057 | 7.2% | 0.7981% | 3.2% |  |
| 2012-01-31 | BBY@2004-01-02 | BBY | 0.13593 | -5.6% | -0.7659% | -3.1% |  |
| 2020-02-03 | PLCE@2004-01-02 | PLCE | 0.13348 | 5.6% | 0.7516% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.48 | -0.28 | -0.47 |

## Trials

Trials in this window, every evaluation counted: **11,986**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
