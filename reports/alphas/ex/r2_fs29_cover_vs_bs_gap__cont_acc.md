# r2_fs29_cover_vs_bs_gap__cont_acc

__dec_cont dated by the acceptance rule.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.95 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.80 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 187% / 28% / 86% |
| rank IC (1 session ahead), mean | -0.0052 |
| IC information ratio, annualised | -0.92 |
| IC t-stat (Newey-West, 10 lags) | -3.08 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0044 / 1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.59 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.74% / -0.60% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.69 |
| residual Sharpe after momentum and reversal | 0.95 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.73 |
| rank IC x 100 | -0.52 | -0.21 |
| IC t-stat | -3.08 | -1.39 |
| P&L t-stat, gross, unsmoothed | 2.59 | 2.21 |
| Sharpe, gross, best-net half-life | 0.55 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.20 |
| best-net half-life | 20 | 20 |
| style R² | 0.25 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.82 | **0.95** | -0.16 | -0.01 | 0.06 |
| unsmoothed (h0) | 0.82 | 0.95 | -0.16 | -0.01 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.06 | -0.18 | 0.03 | -0.04 | 0.03 | -0.35 | 0.00 | -0.28 | 0.04 | 0.25 | 0.30 | 0.32 | 0.27 | -0.23 | 0.25 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.82 | 0.06% | 2.16% | 17.2% |
| 2 | 0.00 | 0.74 | 0.01% | 1.85% | 14.7% |
| 5 | 0.06 | 0.71 | 0.15% | 1.52% | 12.1% |
| 10 | 0.07 | 0.60 | 0.16% | 0.97% | 7.7% |
| 20 | 0.24 | 0.55 | 0.51% | 0.40% | 3.2% |
| 40 | 0.10 | 0.39 | 0.19% | 0.34% | 2.7% |
| 60 | 0.00 | 0.29 | 0.01% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.52 | -0.50 | -0.45 | -0.56 | -0.63 | -0.60 | -0.55 | -0.53 | -0.49 | -0.58 | -0.54 | -0.54 | -0.58 | -0.68 | -0.69 | -0.71 | -0.66 | -0.71 | -0.67 | -0.72 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.94 | 0.12 | -0.61 | 0.12 | -0.61 | 0.48 | 0.13 |
| 2013 | -0.31 | 1.20 | 0.24 | 1.20 | 0.24 | 0.96 | 0.58 |
| 2014 | -0.94 | 0.46 | -0.52 | 0.46 | -0.52 | -0.14 | -0.54 |
| 2015 | -0.76 | 1.59 | 0.72 | 1.59 | 0.72 | 0.63 | 0.35 |
| 2016 | 0.05 | 1.61 | 0.74 | 1.61 | 0.74 | 2.57 | 2.26 |
| 2017 | -0.10 | 1.10 | 0.18 | 1.10 | 0.18 | 0.32 | -0.04 |
| 2018 | -0.28 | -0.15 | -1.03 | -0.15 | -1.03 | -0.35 | -0.72 |
| 2019 | -1.15 | -1.04 | -1.92 | -1.04 | -1.92 | 0.07 | -0.19 |
| 2020 | 0.82 | 1.57 | 0.98 | 1.57 | 0.98 | -0.51 | -0.78 |
| 2021 | -1.53 | 1.33 | 0.59 | 1.33 | 0.59 | 1.64 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.82

- Top 1% of name-days: 187% of the gross P&L (28% of the absolute contributions); top 10 names: 86%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.42% against 2.47%).
- Against the market: long side 2.22% a year (Sharpe 0.64), short side 0.23% (Sharpe 0.10; positive = its names lagged the market); long share 91%. Raw: long 10.10%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.16% | 0.08 | 0.27 |
| mid | 28% | 0.68% | 0.32 | 0.32 |
| high | 66% | 1.63% | 0.82 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGO@2004-04-23 | AGO | 0.425% | 17.2% | 1684 |
| BBY@2004-01-02 | BBY | 0.227% | 9.2% | 1614 |
| KMX@2004-01-02 | KMX | 0.227% | 9.2% | 1582 |
| GME@2004-01-02 | GME | 0.219% | 8.9% | 1493 |
| FFIV@2004-01-02 | FFIV | 0.191% | 7.7% | 1684 |
| CTRN@2005-05-18 | CTRN | 0.171% | 6.9% | 1599 |
| ZUMZ@2005-05-06 | ZUMZ | 0.169% | 6.8% | 1669 |
| KFY@2004-01-02 | KFY | 0.169% | 6.8% | 1670 |
| DVA@2004-01-02 | DVA | 0.168% | 6.8% | 1685 |
| WRLD@2004-01-02 | WRLD | 0.152% | 6.1% | 1346 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-02 | AGO@2004-04-23 | AGO | 0.13238 | 16.4% | 2.1722% | 8.8% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | 0.14020 | 12.4% | 1.7385% | 7.0% |  |
| 2020-10-26 | JBL@2004-01-02 | JBL | 0.23779 | -4.5% | -1.0712% | -4.3% |  |
| 2020-10-05 | AGO@2004-04-23 | AGO | 0.12906 | 8.1% | 1.0511% | 4.3% |  |
| 2012-10-26 | DV@2004-01-02 | DV | 0.04164 | 24.9% | 1.0379% | 4.2% |  |
| 2020-01-31 | PLCE@2004-01-02 | PLCE | 0.17618 | -5.5% | -0.9761% | -4.0% |  |
| 2020-07-29 | WRLD@2004-01-02 | WRLD | 0.22170 | 4.1% | 0.8991% | 3.6% |  |
| 2018-02-01 | GES@2004-01-02 | GES | 0.04804 | -17.7% | -0.8525% | -3.5% |  |
| 2012-01-31 | BBY@2004-01-02 | BBY | 0.13598 | -5.6% | -0.7662% | -3.1% |  |
| 2020-07-30 | WRLD@2004-01-02 | WRLD | 0.10386 | 7.2% | 0.7497% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.48 | -0.37 | -0.40 |

## Trials

Trials in this window, every evaluation counted: **12,490**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
