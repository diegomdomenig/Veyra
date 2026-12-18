# r2_fs29_cover_vs_bs_gap__dec_bin

Decrease leg, binary: 1 where X < -0.3%, 0 for other filers in the 42-session hold.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.72 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.58 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 263% / 22% / 115% |
| rank IC (1 session ahead), mean | -0.0043 |
| IC information ratio, annualised | -0.84 |
| IC t-stat (Newey-West, 10 lags) | -2.83 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0080 / 2.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / -0.62% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.54 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.60 | 0.51 |
| residual Sharpe after momentum and reversal | 0.72 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.57 |
| rank IC x 100 | -0.43 | -0.16 |
| IC t-stat | -2.83 | -1.15 |
| P&L t-stat, gross, unsmoothed | 1.74 | 1.50 |
| Sharpe, gross, best-net half-life | 0.40 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.08 |
| best-net half-life | 20 | 20 |
| style R² | 0.24 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.61 | **0.72** | -0.14 | 0.01 | 0.07 |
| unsmoothed (h0) | 0.60 | 0.67 | -0.11 | 0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | -0.19 | 0.04 | -0.05 | 0.07 | -0.31 | -0.02 | -0.29 | 0.04 | 0.22 | 0.25 | 0.34 | 0.25 | -0.22 | 0.24 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.60 | -0.72% | 2.04% | 16.2% |
| 2 | -0.38 | 0.41 | -0.96% | 1.74% | 13.8% |
| 5 | -0.12 | 0.61 | -0.27% | 1.46% | 11.6% |
| 10 | -0.00 | 0.56 | -0.01% | 0.93% | 7.4% |
| 20 | 0.06 | 0.40 | 0.12% | 0.41% | 3.3% |
| 40 | -0.09 | 0.23 | -0.18% | 0.36% | 2.8% |
| 60 | -0.17 | 0.14 | -0.32% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.43 | -0.40 | -0.45 | -0.48 | -0.53 | -0.52 | -0.45 | -0.40 | -0.43 | -0.41 | -0.50 | -0.52 | -0.47 | -0.56 | -0.62 | -0.62 | -0.63 | -0.65 | -0.66 | -0.70 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.89 | 1.00 | 0.31 | 0.69 | -0.15 | 0.72 | 0.30 |
| 2013 | -0.48 | 0.51 | -0.46 | 0.33 | -0.79 | 0.35 | -0.11 |
| 2014 | -0.42 | -0.44 | -1.38 | -0.53 | -1.66 | -0.97 | -1.42 |
| 2015 | -0.38 | 1.22 | 0.44 | 2.31 | 1.46 | 0.28 | -0.04 |
| 2016 | 0.22 | 0.57 | -0.20 | 1.35 | 0.30 | 2.87 | 2.54 |
| 2017 | -0.34 | 0.51 | -0.46 | 0.07 | -1.01 | 0.04 | -0.35 |
| 2018 | -0.32 | -1.01 | -1.82 | -0.22 | -1.14 | 0.12 | -0.23 |
| 2019 | -0.87 | -0.07 | -0.84 | -0.60 | -1.58 | 0.13 | -0.17 |
| 2020 | 0.17 | 0.53 | -0.00 | 0.57 | -0.09 | -0.96 | -1.24 |
| 2021 | -0.96 | 2.58 | 1.98 | 1.52 | 0.79 | 1.54 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.61

- Top 1% of name-days: 263% of the gross P&L (22% of the absolute contributions); top 10 names: 115%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.35% against 1.44%).
- Against the market: long side 1.80% a year (Sharpe 0.69), short side -0.37% (Sharpe -0.23; positive = its names lagged the market); long share 126%. Raw: long 9.66%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.04% | 0.03 | 0.30 |
| mid | 50% | 0.71% | 0.44 | 0.33 |
| high | 47% | 0.68% | 0.46 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.247% | 17.2% | 1264 |
| HPQ@2004-01-02 | HPQ | 0.195% | 13.6% | 1089 |
| LAKE@2004-01-02 | LAKE | 0.176% | 12.3% | 298 |
| GMCR@2004-01-02 |  | 0.175% | 12.2% | 883 |
| KFY@2004-01-02 | KFY | 0.168% | 11.7% | 2052 |
| AGYS@2004-01-02 | AGYS | 0.146% | 10.1% | 346 |
| WRLD@2004-01-02 | WRLD | 0.144% | 10.1% | 1698 |
| HMST@2012-02-10 | HMST | 0.135% | 9.4% | 992 |
| AGO@2004-04-23 | AGO | 0.132% | 9.2% | 2054 |
| DVA@2004-01-02 | DVA | 0.129% | 9.0% | 2052 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-07-29 | AGYS@2004-01-02 | AGYS | 0.06613 | 20.4% | 1.3500% | 9.4% |  |
| 2020-09-14 | SGMS@2004-01-02 | SGMS | 0.03285 | 39.3% | 1.2919% | 9.0% |  |
| 2020-10-26 | JBL@2004-01-02 | JBL | 0.27412 | -4.5% | -1.2348% | -8.6% |  |
| 2020-10-28 | JBL@2004-01-02 | JBL | 0.13971 | -5.4% | -0.7567% | -5.3% |  |
| 2012-10-26 | DV@2004-01-02 | DV | 0.02729 | 24.9% | 0.6802% | 4.7% |  |
| 2014-02-06 | GMCR@2004-01-02 | GMCR | 0.02555 | 26.2% | 0.6704% | 4.7% |  |
| 2016-10-28 | SYNA@2004-01-02 | SYNA | 0.02984 | -22.3% | -0.6670% | -4.7% |  |
| 2020-10-22 | AGO@2004-04-23 | AGO | 0.17285 | 3.7% | 0.6480% | 4.5% |  |
| 2020-10-29 | JBL@2004-01-02 | JBL | 0.12337 | 4.9% | 0.6088% | 4.2% |  |
| 2020-10-27 | JBL@2004-01-02 | JBL | 0.26240 | -2.1% | -0.5459% | -3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: 284% of the gross P&L (24% of the absolute contributions); top 10 names: 120%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.51% against 1.57%).
- Against the market: long side 1.83% a year (Sharpe 0.64), short side -0.26% (Sharpe -0.14; positive = its names lagged the market); long share 117%. Raw: long 9.65%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.37% | -0.21 | 0.29 |
| mid | 38% | 0.60% | 0.32 | 0.33 |
| high | 86% | 1.34% | 0.82 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.296% | 18.9% | 1043 |
| LAKE@2004-01-02 | LAKE | 0.294% | 18.7% | 258 |
| HPQ@2004-01-02 | HPQ | 0.245% | 15.6% | 886 |
| BBY@2004-01-02 | BBY | 0.205% | 13.0% | 1613 |
| KFY@2004-01-02 | KFY | 0.162% | 10.3% | 1668 |
| LOW@2004-01-02 | LOW | 0.154% | 9.8% | 1626 |
| LRCX@2004-01-02 | LRCX | 0.143% | 9.1% | 1678 |
| WRLD@2004-01-02 | WRLD | 0.132% | 8.4% | 1346 |
| AGO@2004-04-23 | AGO | 0.126% | 8.0% | 1682 |
| DVA@2004-01-02 | DVA | 0.121% | 7.7% | 1685 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | SGMS@2004-01-02 | SGMS | 0.03313 | 39.3% | 1.3028% | 8.3% |  |
| 2020-10-26 | JBL@2004-01-02 | JBL | 0.23827 | -4.5% | -1.0733% | -6.9% |  |
| 2012-10-26 | DV@2004-01-02 | DV | 0.03715 | 24.9% | 0.9260% | 5.9% |  |
| 2020-07-29 | SGMS@2004-01-02 | SGMS | 0.12052 | 7.5% | 0.9018% | 5.8% |  |
| 2020-10-02 | AGO@2004-04-23 | AGO | 0.04919 | 16.4% | 0.8071% | 5.2% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.01369 | 57.2% | 0.7832% | 5.0% |  |
| 2021-02-08 | LAKE@2004-01-02 | LAKE | 0.05008 | 13.4% | 0.6696% | 4.3% |  |
| 2020-10-28 | JBL@2004-01-02 | JBL | 0.12319 | -5.4% | -0.6672% | -4.3% |  |
| 2012-05-02 | CEVA@2004-01-02 | CEVA | 0.02965 | -22.3% | -0.6606% | -4.2% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | 0.05183 | 12.4% | 0.6426% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | -0.22 | -0.43 |

## Trials

Trials in this window, every evaluation counted: **11,230**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
