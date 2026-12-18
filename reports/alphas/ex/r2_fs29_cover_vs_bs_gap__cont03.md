# r2_fs29_cover_vs_bs_gap__cont03

Continuing-buyback leg with both thresholds at -0.3%.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.94 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 200% / 29% / 86% |
| rank IC (1 session ahead), mean | -0.0050 |
| IC information ratio, annualised | -0.88 |
| IC t-stat (Newey-West, 10 lags) | -2.89 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0073 / 1.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.49 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.62% / -0.54% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.81 | 0.68 |
| residual Sharpe after momentum and reversal | 0.94 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.71 |
| rank IC x 100 | -0.50 | -0.15 |
| IC t-stat | -2.89 | -0.95 |
| P&L t-stat, gross, unsmoothed | 2.49 | 2.10 |
| Sharpe, gross, best-net half-life | 0.51 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.18 |
| best-net half-life | 20 | 20 |
| style R² | 0.25 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.81 | **0.94** | -0.15 | -0.03 | 0.05 |
| unsmoothed (h0) | 0.81 | 0.94 | -0.15 | -0.03 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.06 | -0.19 | 0.03 | -0.04 | 0.02 | -0.35 | 0.00 | -0.28 | 0.04 | 0.25 | 0.30 | 0.32 | 0.27 | -0.22 | 0.25 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.81 | 0.03% | 2.19% | 17.4% |
| 2 | -0.22 | 0.52 | -0.63% | 1.87% | 14.9% |
| 5 | -0.09 | 0.59 | -0.23% | 1.55% | 12.3% |
| 10 | 0.03 | 0.56 | 0.06% | 0.98% | 7.8% |
| 20 | 0.21 | 0.51 | 0.44% | 0.40% | 3.2% |
| 40 | 0.08 | 0.37 | 0.17% | 0.34% | 2.7% |
| 60 | -0.02 | 0.26 | -0.04% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.50 | -0.43 | -0.50 | -0.54 | -0.66 | -0.60 | -0.54 | -0.46 | -0.51 | -0.52 | -0.60 | -0.58 | -0.60 | -0.65 | -0.68 | -0.71 | -0.69 | -0.71 | -0.74 | -0.70 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.79 | 0.30 | -0.41 | 0.30 | -0.41 | 0.29 | -0.06 |
| 2013 | -0.11 | 1.44 | 0.47 | 1.44 | 0.47 | 0.77 | 0.38 |
| 2014 | -1.10 | -0.18 | -1.13 | -0.18 | -1.13 | -0.34 | -0.73 |
| 2015 | -0.72 | 1.60 | 0.76 | 1.60 | 0.76 | 0.90 | 0.62 |
| 2016 | 0.13 | 1.46 | 0.54 | 1.46 | 0.54 | 2.30 | 1.98 |
| 2017 | -0.11 | 0.72 | -0.20 | 0.72 | -0.20 | 0.36 | 0.00 |
| 2018 | -0.45 | -0.26 | -1.15 | -0.26 | -1.15 | -0.35 | -0.70 |
| 2019 | -1.13 | -0.60 | -1.50 | -0.60 | -1.50 | 0.09 | -0.17 |
| 2020 | 0.83 | 1.64 | 1.05 | 1.64 | 1.05 | -0.49 | -0.76 |
| 2021 | -1.55 | 1.54 | 0.80 | 1.54 | 0.80 | 1.57 | 1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.81

- Top 1% of name-days: 200% of the gross P&L (29% of the absolute contributions); top 10 names: 86%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 2.40% against 2.47%).
- Against the market: long side 2.18% a year (Sharpe 0.62), short side 0.27% (Sharpe 0.12; positive = its names lagged the market); long share 89%. Raw: long 10.03%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.27% | 0.14 | 0.27 |
| mid | 17% | 0.42% | 0.20 | 0.32 |
| high | 72% | 1.78% | 0.85 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGO@2004-04-23 | AGO | 0.375% | 15.2% | 1682 |
| GME@2004-01-02 | GME | 0.225% | 9.1% | 1493 |
| BBY@2004-01-02 | BBY | 0.216% | 8.7% | 1613 |
| LOW@2004-01-02 | LOW | 0.216% | 8.7% | 1626 |
| DVA@2004-01-02 | DVA | 0.197% | 8.0% | 1685 |
| JBL@2004-01-02 | JBL | 0.192% | 7.7% | 1596 |
| GMCR@2004-01-02 |  | 0.186% | 7.5% | 724 |
| LRCX@2004-01-02 | LRCX | 0.179% | 7.3% | 1678 |
| WRLD@2004-01-02 | WRLD | 0.176% | 7.1% | 1346 |
| KMX@2004-01-02 | KMX | 0.175% | 7.1% | 1580 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-02 | AGO@2004-04-23 | AGO | 0.13232 | 16.4% | 2.1712% | 8.8% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | 0.13906 | 12.4% | 1.7243% | 7.0% |  |
| 2020-01-31 | PLCE@2004-01-02 | PLCE | 0.20757 | -5.5% | -1.1501% | -4.7% |  |
| 2012-10-26 | DV@2004-01-02 | DV | 0.04302 | 24.9% | 1.0723% | 4.3% |  |
| 2020-10-05 | AGO@2004-04-23 | AGO | 0.12982 | 8.1% | 1.0573% | 4.3% |  |
| 2020-07-29 | WRLD@2004-01-02 | WRLD | 0.21353 | 4.1% | 0.8660% | 3.5% |  |
| 2020-07-30 | WRLD@2004-01-02 | WRLD | 0.11057 | 7.2% | 0.7981% | 3.2% |  |
| 2018-02-01 | GES@2004-01-02 | GES | 0.04362 | -17.7% | -0.7741% | -3.1% |  |
| 2012-01-31 | BBY@2004-01-02 | BBY | 0.13593 | -5.6% | -0.7659% | -3.1% |  |
| 2014-01-29 | FRAN@2011-07-22 | FRAN | 0.12798 | -6.0% | -0.7635% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.48 | -0.33 | -0.47 |

## Trials

Trials in this window, every evaluation counted: **12,322**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
