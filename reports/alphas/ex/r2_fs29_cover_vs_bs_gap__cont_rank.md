# r2_fs29_cover_vs_bs_gap__cont_rank

__dec_cont ranked by the post-quarter fall -X (0 for other filers).

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.97 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.82 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 185% / 28% / 70% |
| rank IC (1 session ahead), mean | -0.0052 |
| IC information ratio, annualised | -0.91 |
| IC t-stat (Newey-West, 10 lags) | -3.06 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0034 / 0.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.63 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.05% |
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
| residual Sharpe after momentum and reversal | 0.97 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.73 |
| rank IC x 100 | -0.52 | -0.19 |
| IC t-stat | -3.06 | -1.21 |
| P&L t-stat, gross, unsmoothed | 2.63 | 2.20 |
| Sharpe, gross, best-net half-life | 0.52 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.19 |
| best-net half-life | 20 | 20 |
| style R² | 0.25 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.97** | -0.16 | -0.01 | 0.06 |
| unsmoothed (h0) | 0.84 | 0.97 | -0.16 | -0.01 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.06 | -0.18 | 0.03 | -0.04 | 0.03 | -0.35 | -0.00 | -0.28 | 0.04 | 0.25 | 0.30 | 0.32 | 0.27 | -0.23 | 0.25 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.84 | 0.11% | 2.16% | 17.2% |
| 2 | -0.14 | 0.60 | -0.39% | 1.85% | 14.6% |
| 5 | 0.02 | 0.68 | 0.05% | 1.52% | 12.1% |
| 10 | 0.11 | 0.65 | 0.26% | 0.97% | 7.7% |
| 20 | 0.22 | 0.52 | 0.46% | 0.40% | 3.2% |
| 40 | 0.09 | 0.38 | 0.17% | 0.34% | 2.7% |
| 60 | 0.00 | 0.29 | 0.01% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.52 | -0.47 | -0.51 | -0.57 | -0.65 | -0.59 | -0.52 | -0.45 | -0.50 | -0.53 | -0.57 | -0.56 | -0.59 | -0.65 | -0.71 | -0.70 | -0.69 | -0.69 | -0.71 | -0.73 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.82 | 0.39 | -0.33 | 0.39 | -0.33 | 0.47 | 0.12 |
| 2013 | -0.41 | 1.17 | 0.22 | 1.17 | 0.22 | 0.91 | 0.53 |
| 2014 | -0.91 | 0.61 | -0.37 | 0.61 | -0.37 | -0.18 | -0.58 |
| 2015 | -0.69 | 1.60 | 0.76 | 1.60 | 0.76 | 0.58 | 0.30 |
| 2016 | 0.10 | 1.65 | 0.74 | 1.65 | 0.74 | 2.56 | 2.25 |
| 2017 | -0.15 | 0.94 | -0.00 | 0.94 | -0.00 | 0.27 | -0.09 |
| 2018 | -0.49 | -0.70 | -1.60 | -0.70 | -1.60 | -0.38 | -0.74 |
| 2019 | -1.06 | -0.70 | -1.62 | -0.70 | -1.62 | 0.03 | -0.22 |
| 2020 | 0.84 | 1.45 | 0.87 | 1.45 | 0.87 | -0.52 | -0.78 |
| 2021 | -1.53 | 1.62 | 0.86 | 1.62 | 0.86 | 1.61 | 1.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: 185% of the gross P&L (28% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.43% against 2.52%).
- Against the market: long side 2.19% a year (Sharpe 0.64), short side 0.30% (Sharpe 0.14; positive = its names lagged the market); long share 88%. Raw: long 10.04%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.21% | 0.11 | 0.28 |
| mid | 17% | 0.43% | 0.21 | 0.32 |
| high | 75% | 1.88% | 0.96 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGO@2004-04-23 | AGO | 0.357% | 14.2% | 1682 |
| GME@2004-01-02 | GME | 0.242% | 9.6% | 1493 |
| KMX@2004-01-02 | KMX | 0.218% | 8.7% | 1580 |
| BBY@2004-01-02 | BBY | 0.203% | 8.1% | 1613 |
| LOW@2004-01-02 | LOW | 0.196% | 7.8% | 1626 |
| DVA@2004-01-02 | DVA | 0.185% | 7.4% | 1685 |
| FFIV@2004-01-02 | FFIV | 0.175% | 6.9% | 1685 |
| ZUMZ@2005-05-06 | ZUMZ | 0.168% | 6.7% | 1669 |
| KFY@2004-01-02 | KFY | 0.167% | 6.6% | 1668 |
| RGS@2004-01-02 | RGS | -0.161% | -6.4% | 1318 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-02 | AGO@2004-04-23 | AGO | 0.13230 | 16.4% | 2.1709% | 8.6% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | 0.13941 | 12.4% | 1.7287% | 6.9% |  |
| 2020-01-31 | PLCE@2004-01-02 | PLCE | 0.21079 | -5.5% | -1.1679% | -4.6% |  |
| 2012-10-26 | DV@2004-01-02 | DV | 0.04304 | 24.9% | 1.0728% | 4.3% |  |
| 2020-10-26 | JBL@2004-01-02 | JBL | 0.23682 | -4.5% | -1.0668% | -4.2% |  |
| 2020-10-05 | AGO@2004-04-23 | AGO | 0.12982 | 8.1% | 1.0572% | 4.2% |  |
| 2020-07-29 | WRLD@2004-01-02 | WRLD | 0.21353 | 4.1% | 0.8660% | 3.4% |  |
| 2020-07-30 | WRLD@2004-01-02 | WRLD | 0.11123 | 7.2% | 0.8029% | 3.2% |  |
| 2012-01-31 | BBY@2004-01-02 | BBY | 0.13891 | -5.6% | -0.7827% | -3.1% |  |
| 2018-02-01 | GES@2004-01-02 | GES | 0.04358 | -17.7% | -0.7735% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.47 | -0.28 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **12,406**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
