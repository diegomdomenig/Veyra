# r2_fs29_cover_vs_bs_gap__dec_big

Decrease leg in the more liquid half (63-session dollar volume) only.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.81 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.59 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 182% / 19% / 105% |
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.75 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | 0.0058 / 1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.04 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 8.0% |
| cost-model cost a year | 2.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.50% / -0.75% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 16% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.58 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.64 | 0.56 |
| residual Sharpe after momentum and reversal | 0.81 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.57 |
| rank IC x 100 | -0.30 | -0.21 |
| IC t-stat | -1.75 | -1.20 |
| P&L t-stat, gross, unsmoothed | 2.04 | 1.76 |
| Sharpe, gross, best-net half-life | 0.66 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.20 |
| best-net half-life | 10 | 10 |
| style R² | 0.14 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.66 | **0.81** | -0.17 | -0.01 | 0.08 |
| unsmoothed (h0) | 0.64 | 0.76 | -0.17 | -0.01 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.03 | -0.14 | 0.08 | -0.04 | 0.00 | -0.28 | 0.02 | -0.23 | 0.03 | 0.18 | 0.18 | 0.19 | 0.18 | -0.20 | 0.14 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.64 | -0.41% | 2.22% | 17.6% |
| 2 | -0.15 | 0.50 | -0.50% | 1.86% | 14.8% |
| 5 | 0.02 | 0.61 | 0.06% | 1.54% | 12.2% |
| 10 | 0.19 | 0.66 | 0.50% | 1.01% | 8.0% |
| 20 | -0.01 | 0.29 | -0.02% | 0.48% | 3.8% |
| 40 | -0.05 | 0.24 | -0.11% | 0.42% | 3.3% |
| 60 | -0.07 | 0.23 | -0.14% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.31 | -0.36 | -0.39 | -0.41 | -0.33 | -0.32 | -0.29 | -0.26 | -0.17 | -0.33 | -0.29 | -0.19 | -0.25 | -0.26 | -0.40 | -0.34 | -0.24 | -0.30 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.45 | -0.03 | -0.52 | 0.55 | -0.20 | -0.03 | -0.52 |
| 2013 | -0.26 | 1.14 | 0.57 | 1.06 | 0.13 | 1.14 | 0.57 |
| 2014 | -0.30 | 0.75 | 0.13 | 0.37 | -0.48 | 0.75 | 0.13 |
| 2015 | -0.24 | 0.22 | -0.25 | 0.68 | -0.11 | 0.22 | -0.25 |
| 2016 | 0.25 | 1.65 | 1.17 | 1.07 | 0.17 | 1.65 | 1.17 |
| 2017 | -0.42 | 1.07 | 0.51 | 0.39 | -0.43 | 1.07 | 0.51 |
| 2018 | -0.19 | -0.36 | -0.89 | -1.06 | -1.91 | -0.36 | -0.89 |
| 2019 | -0.78 | 0.81 | 0.27 | -0.13 | -1.05 | 0.81 | 0.27 |
| 2020 | 1.03 | -0.04 | -0.40 | 0.78 | 0.20 | -0.04 | -0.40 |
| 2021 | -0.53 | 1.71 | 1.32 | 2.18 | 1.52 | 1.71 | 1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.66

- Top 1% of name-days: 182% of the gross P&L (19% of the absolute contributions); top 10 names: 105%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.54% against 1.76%).
- Against the market: long side 2.50% a year (Sharpe 0.84), short side -0.75% (Sharpe -0.33; positive = its names lagged the market); long share 143%. Raw: long 10.37%, short -8.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.01% | -0.25 | 0.00 |
| mid | 56% | 0.98% | 0.51 | 0.35 |
| high | 45% | 0.79% | 0.36 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HPQ@2004-01-02 | HPQ | 0.216% | 12.3% | 1267 |
| LOW@2004-01-02 | LOW | 0.208% | 11.8% | 2306 |
| TRGP@2010-12-07 | TRGP | 0.206% | 11.7% | 1756 |
| JBL@2004-01-02 | JBL | 0.199% | 11.3% | 2180 |
| GMCR@2004-01-02 |  | 0.199% | 11.3% | 1004 |
| PANL@2004-01-02 | OLED | 0.191% | 10.9% | 1613 |
| DVA@2004-01-02 | DVA | 0.185% | 10.5% | 2337 |
| TTWO@2004-01-02 | TTWO | 0.159% | 9.0% | 2145 |
| MYGN@2004-01-02 | MYGN | 0.157% | 8.9% | 1320 |
| PLCE@2004-01-02 | PLCE | 0.133% | 7.6% | 1694 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-23 | SGMS@2004-01-02 | SGMS | 0.08662 | -9.8% | -0.8516% | -4.8% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.01063 | 71.9% | 0.7645% | 4.4% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.01135 | 62.1% | 0.7052% | 4.0% |  |
| 2020-09-25 | SGMS@2004-01-02 | SGMS | 0.08651 | 8.1% | 0.6967% | 4.0% |  |
| 2020-08-06 | GMED@2012-08-03 | GMED | 0.04847 | 14.1% | 0.6850% | 3.9% |  |
| 2020-09-24 | SGMS@2004-01-02 | SGMS | 0.08652 | 7.7% | 0.6620% | 3.8% |  |
| 2019-11-08 | UBNT@2011-10-14 | UI | 0.01689 | 36.0% | 0.6075% | 3.5% |  |
| 2020-10-09 | EBAY@2004-01-02 | EBAY | 0.09019 | 6.5% | 0.5836% | 3.3% |  |
| 2020-09-18 | SGMS@2004-01-02 | SGMS | 0.08480 | 6.8% | 0.5800% | 3.3% |  |
| 2020-11-09 | TRGP@2010-12-07 | TRGP | 0.03589 | 15.5% | 0.5548% | 3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: 173% of the gross P&L (22% of the absolute contributions); top 10 names: 103%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 2.05% against 2.06%).
- Against the market: long side 2.64% a year (Sharpe 0.75), short side -0.59% (Sharpe -0.21; positive = its names lagged the market); long share 129%. Raw: long 10.13%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 1% | 0.02% | 0.01 | 0.32 |
| high | 99% | 2.03% | 0.72 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HPQ@2004-01-02 | HPQ | 0.430% | 20.9% | 886 |
| BBY@2004-01-02 | BBY | 0.333% | 16.2% | 1564 |
| LOW@2004-01-02 | LOW | 0.332% | 16.1% | 1617 |
| TOL@2004-01-02 | TOL | 0.251% | 12.2% | 271 |
| DHI@2004-01-02 | DHI | -0.211% | -10.2% | 1120 |
| PLCE@2004-01-02 | PLCE | 0.204% | 9.9% | 1123 |
| DVA@2004-01-02 | DVA | 0.201% | 9.8% | 1672 |
| LRCX@2004-01-02 | LRCX | 0.201% | 9.8% | 1676 |
| FFIV@2004-01-02 | FFIV | 0.192% | 9.3% | 1685 |
| JBL@2004-01-02 | JBL | 0.188% | 9.1% | 1528 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-07 | PANL@2004-01-02 | OLED | 0.38018 | 2.8% | 1.0547% | 5.1% |  |
| 2018-01-30 | SMG@2004-01-02 | SMG | 0.07346 | -14.2% | -1.0426% | -5.1% |  |
| 2020-10-28 | JBL@2004-01-02 | JBL | 0.18602 | -5.4% | -1.0075% | -4.9% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.01451 | 67.9% | 0.9847% | 4.8% |  |
| 2020-09-23 | SGMS@2004-01-02 | SGMS | 0.09338 | -9.8% | -0.9180% | -4.5% |  |
| 2015-01-14 | GME@2004-01-02 | GME | 0.08376 | 10.5% | 0.8792% | 4.3% |  |
| 2020-07-10 | BHFWV@2017-07-17 | BHF | 0.14323 | 6.1% | 0.8764% | 4.3% |  |
| 2020-10-26 | JBL@2004-01-02 | JBL | 0.18835 | -4.5% | -0.8484% | -4.1% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.01164 | 71.9% | 0.8374% | 4.1% |  |
| 2012-10-26 | DV@2004-01-02 | DV | 0.03292 | 24.9% | 0.8205% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.22 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **11,510**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
