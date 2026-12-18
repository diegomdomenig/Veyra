# r2_fs29_cover_vs_bs_gap__dec

Decrease leg: -X where X < -0.3% (falling count), 0 for other filers in the 42-session hold (long the falling counts against the other filers).

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.72 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 251% / 22% / 114% |
| rank IC (1 session ahead), mean | -0.0043 |
| IC information ratio, annualised | -0.83 |
| IC t-stat (Newey-West, 10 lags) | -2.82 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0069 / 1.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / -0.61% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.54 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.60 | 0.52 |
| residual Sharpe after momentum and reversal | 0.72 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.58 |
| rank IC x 100 | -0.43 | -0.20 |
| IC t-stat | -2.82 | -1.43 |
| P&L t-stat, gross, unsmoothed | 1.74 | 1.52 |
| Sharpe, gross, best-net half-life | 0.39 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.07 |
| best-net half-life | 20 | 20 |
| style R² | 0.24 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.61 | **0.72** | -0.14 | 0.02 | 0.07 |
| unsmoothed (h0) | 0.60 | 0.66 | -0.11 | 0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | -0.19 | 0.04 | -0.05 | 0.07 | -0.31 | -0.03 | -0.28 | 0.04 | 0.22 | 0.25 | 0.34 | 0.25 | -0.22 | 0.24 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.60 | -0.72% | 2.04% | 16.2% |
| 2 | -0.39 | 0.40 | -0.99% | 1.75% | 13.9% |
| 5 | -0.11 | 0.61 | -0.25% | 1.46% | 11.6% |
| 10 | 0.01 | 0.57 | 0.03% | 0.93% | 7.4% |
| 20 | 0.06 | 0.39 | 0.12% | 0.41% | 3.3% |
| 40 | -0.09 | 0.23 | -0.17% | 0.36% | 2.8% |
| 60 | -0.16 | 0.15 | -0.30% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.43 | -0.39 | -0.45 | -0.47 | -0.52 | -0.51 | -0.43 | -0.39 | -0.41 | -0.40 | -0.49 | -0.50 | -0.46 | -0.54 | -0.61 | -0.61 | -0.61 | -0.64 | -0.65 | -0.68 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.92 | 0.97 | 0.29 | 0.74 | -0.09 | 0.69 | 0.28 |
| 2013 | -0.45 | 0.53 | -0.45 | 0.34 | -0.79 | 0.33 | -0.12 |
| 2014 | -0.40 | -0.37 | -1.29 | -0.48 | -1.61 | -0.91 | -1.36 |
| 2015 | -0.34 | 1.21 | 0.43 | 2.24 | 1.40 | 0.29 | -0.03 |
| 2016 | 0.18 | 0.66 | -0.11 | 1.43 | 0.38 | 2.85 | 2.53 |
| 2017 | -0.34 | 0.52 | -0.44 | 0.05 | -1.03 | 0.05 | -0.34 |
| 2018 | -0.35 | -1.06 | -1.86 | -0.30 | -1.23 | 0.07 | -0.29 |
| 2019 | -0.82 | -0.02 | -0.79 | -0.51 | -1.49 | 0.15 | -0.14 |
| 2020 | 0.21 | 0.52 | -0.01 | 0.54 | -0.12 | -0.97 | -1.24 |
| 2021 | -1.00 | 2.57 | 1.97 | 1.47 | 0.75 | 1.53 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.61

- Top 1% of name-days: 251% of the gross P&L (22% of the absolute contributions); top 10 names: 114%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.38% against 1.46%).
- Against the market: long side 1.81% a year (Sharpe 0.69), short side -0.36% (Sharpe -0.22; positive = its names lagged the market); long share 125%. Raw: long 9.68%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.04% | 0.03 | 0.30 |
| mid | 51% | 0.74% | 0.46 | 0.33 |
| high | 46% | 0.68% | 0.45 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.243% | 16.6% | 1264 |
| HPQ@2004-01-02 | HPQ | 0.192% | 13.1% | 1089 |
| GMCR@2004-01-02 |  | 0.187% | 12.8% | 883 |
| LAKE@2004-01-02 | LAKE | 0.183% | 12.6% | 298 |
| KFY@2004-01-02 | KFY | 0.161% | 11.1% | 2052 |
| WRLD@2004-01-02 | WRLD | 0.148% | 10.1% | 1698 |
| AGYS@2004-01-02 | AGYS | 0.144% | 9.9% | 346 |
| HMST@2012-02-10 | HMST | 0.137% | 9.4% | 992 |
| DVA@2004-01-02 | DVA | 0.134% | 9.2% | 2052 |
| AGO@2004-04-23 | AGO | 0.132% | 9.1% | 2054 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-07-29 | AGYS@2004-01-02 | AGYS | 0.06562 | 20.4% | 1.3396% | 9.2% |  |
| 2020-09-14 | SGMS@2004-01-02 | SGMS | 0.03238 | 39.3% | 1.2733% | 8.7% |  |
| 2020-10-26 | JBL@2004-01-02 | JBL | 0.27271 | -4.5% | -1.2285% | -8.4% |  |
| 2020-10-28 | JBL@2004-01-02 | JBL | 0.13917 | -5.4% | -0.7537% | -5.2% |  |
| 2014-02-06 | GMCR@2004-01-02 | GMCR | 0.02685 | 26.2% | 0.7045% | 4.8% |  |
| 2016-10-28 | SYNA@2004-01-02 | SYNA | 0.03121 | -22.3% | -0.6975% | -4.8% |  |
| 2012-10-26 | DV@2004-01-02 | DV | 0.02754 | 24.9% | 0.6864% | 4.7% |  |
| 2020-10-22 | AGO@2004-04-23 | AGO | 0.17222 | 3.7% | 0.6456% | 4.4% |  |
| 2020-10-29 | JBL@2004-01-02 | JBL | 0.12323 | 4.9% | 0.6081% | 4.2% |  |
| 2020-10-27 | JBL@2004-01-02 | JBL | 0.26099 | -2.1% | -0.5429% | -3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: 275% of the gross P&L (24% of the absolute contributions); top 10 names: 119%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.53% against 1.57%).
- Against the market: long side 1.86% a year (Sharpe 0.65), short side -0.29% (Sharpe -0.15; positive = its names lagged the market); long share 119%. Raw: long 9.69%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | -0.40% | -0.23 | 0.29 |
| mid | 42% | 0.66% | 0.35 | 0.33 |
| high | 83% | 1.31% | 0.80 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LAKE@2004-01-02 | LAKE | 0.303% | 19.2% | 258 |
| SGMS@2004-01-02 | SGMS | 0.291% | 18.5% | 1043 |
| HPQ@2004-01-02 | HPQ | 0.235% | 15.0% | 886 |
| BBY@2004-01-02 | BBY | 0.191% | 12.1% | 1613 |
| LOW@2004-01-02 | LOW | 0.161% | 10.2% | 1626 |
| KFY@2004-01-02 | KFY | 0.158% | 10.0% | 1668 |
| LRCX@2004-01-02 | LRCX | 0.146% | 9.3% | 1678 |
| WRLD@2004-01-02 | WRLD | 0.136% | 8.6% | 1346 |
| DVA@2004-01-02 | DVA | 0.126% | 8.0% | 1685 |
| AGO@2004-04-23 | AGO | 0.125% | 7.9% | 1682 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | SGMS@2004-01-02 | SGMS | 0.03266 | 39.3% | 1.2845% | 8.2% |  |
| 2020-10-26 | JBL@2004-01-02 | JBL | 0.23683 | -4.5% | -1.0669% | -6.8% |  |
| 2012-10-26 | DV@2004-01-02 | DV | 0.03766 | 24.9% | 0.9387% | 6.0% |  |
| 2020-07-29 | SGMS@2004-01-02 | SGMS | 0.11897 | 7.5% | 0.8902% | 5.7% |  |
| 2020-10-02 | AGO@2004-04-23 | AGO | 0.04892 | 16.4% | 0.8026% | 5.1% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.01363 | 57.2% | 0.7798% | 5.0% |  |
| 2021-02-08 | LAKE@2004-01-02 | LAKE | 0.05228 | 13.4% | 0.6989% | 4.4% |  |
| 2012-05-02 | CEVA@2004-01-02 | CEVA | 0.03002 | -22.3% | -0.6688% | -4.3% |  |
| 2020-10-28 | JBL@2004-01-02 | JBL | 0.12267 | -5.4% | -0.6644% | -4.2% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | 0.05196 | 12.4% | 0.6443% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | -0.22 | -0.43 |

## Trials

Trials in this window, every evaluation counted: **10,054**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
