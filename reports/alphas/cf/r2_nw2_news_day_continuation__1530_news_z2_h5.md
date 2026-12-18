# r2_nw2_news_day_continuation__1530_news_z2_h5

[1530] any non-LIST article known by 15:30 of t (not earnings), |z1530[t]| >= 2, H = 5.

Family NW, catalogue idea NW2; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.18** |
| Sharpe, gross, unsmoothed | -0.52 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.16 / -0.49 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.02 / -0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 259% / 22% / 299% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -1.35 |
| IC t-stat (Newey-West, 10 lags) | -2.00 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0087 / -1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.71 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 5.8% |
| cost-model cost a year | 2.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.82% / 2.36% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.13 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | -0.52 | -0.81 |
| residual Sharpe after momentum and reversal | 0.16 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | 0.04 |
| rank IC x 100 | -0.22 | -0.15 |
| IC t-stat | -2.00 | -1.16 |
| P&L t-stat, gross, unsmoothed | -0.71 | -1.14 |
| Sharpe, gross, best-net half-life | 0.18 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.17 |
| best-net half-life | 40 | 40 |
| style R² | 0.37 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.18 | **0.16** | 0.25 | -0.20 | 0.31 |
| unsmoothed (h0) | -0.52 | -0.49 | -0.09 | -0.88 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.44 | -0.37 | -0.04 | -0.01 | 0.01 | -0.32 | 0.43 | 0.28 | -0.17 | 0.30 | -0.02 | -0.06 | 0.05 | -0.02 | -0.05 | 0.37 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.23 | -0.52 | -18.86% | 10.63% | 84.4% |
| 2 | -1.50 | -0.94 | -13.68% | 4.83% | 38.3% |
| 5 | -1.13 | -0.63 | -6.54% | 2.67% | 21.2% |
| 10 | -0.59 | -0.13 | -2.42% | 1.64% | 13.0% |
| 20 | -0.21 | 0.18 | -0.70% | 1.04% | 8.2% |
| 40 | -0.16 | 0.18 | -0.46% | 0.74% | 5.8% |
| 60 | -0.56 | -0.23 | -1.53% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.01 | -0.06 | 0.06 | 0.12 | -0.02 | -0.07 | -0.03 | -0.16 | -0.10 | 0.03 | 0.09 | 0.09 | 0.03 | -0.01 | 0.11 | -0.02 | 0.16 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.08 | 0.55 | 0.25 | 0.22 | -0.76 | 0.55 | 0.25 |
| 2023 | -0.36 | -0.30 | -0.69 | -0.99 | -1.58 | -0.30 | -0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.18

- Top 1% of name-days: 259% of the gross P&L (22% of the absolute contributions); top 10 names: 299%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.05% against 0.52%).
- Against the market: long side -1.82% a year (Sharpe -0.81), short side 2.36% (Sharpe 0.86; positive = its names lagged the market); long share -339%. Raw: long -0.92%, short 1.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 160% | 0.84% | 0.57 | 0.26 |
| mid | -22% | -0.11% | -0.06 | 0.35 |
| high | -38% | -0.20% | -0.14 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APRN@2017-06-29 | APRN | 0.469% | 89.4% | 21 |
| TGTX@2013-05-30 | TGTX | 0.369% | 70.4% | 222 |
| SI@2019-11-07 | SI | 0.365% | 69.6% | 202 |
| NVAX@2004-01-02 | NVAX | 0.313% | 59.7% | 501 |
| OLPX@2021-09-30 | OLPX | 0.311% | 59.2% | 81 |
| TPTX@2019-04-17 |  | 0.292% | 55.6% | 168 |
| DWAC@2021-09-30 | DWAC | -0.285% | -54.4% | 304 |
| EPAM@2012-02-08 | EPAM | -0.253% | -48.2% | 501 |
| VACQ@2020-11-24 | RKLB | -0.248% | -47.3% | 162 |
| FCNCA@2004-01-02 | FCNCA | 0.237% | 45.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00404 | 118.4% | 0.4780% | 45.8% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | -0.00757 | -56.7% | 0.4293% | 41.2% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00479 | 66.5% | -0.3183% | -30.5% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00157 | 198.9% | -0.3115% | -29.9% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00347 | 82.8% | -0.2876% | -27.6% |  |
| 2023-05-04 | IMGN@2004-01-02 | IMGN | 0.03455 | 8.3% | 0.2875% | 27.6% |  |
| 2022-10-05 | APRN@2017-06-29 | APRN | -0.03903 | -7.3% | 0.2862% | 27.5% |  |
| 2022-10-07 | APRN@2017-06-29 | APRN | -0.03419 | -7.9% | 0.2715% | 26.0% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00316 | -83.1% | 0.2630% | 25.2% | yes |
| 2023-07-05 | BTAI@2018-03-08 | BTAI | -0.00619 | 42.3% | -0.2616% | -25.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.52

- Top 1% of name-days: 17% of the gross P&L (18% of the absolute contributions); top 10 names: 82%.
- Returns clipped at ±30%: gross Sharpe -0.39 (return a year -4.60% against -7.99%).
- Against the market: long side 1.48% a year (Sharpe 0.19), short side -9.51% (Sharpe -0.69; positive = its names lagged the market); long share -18%. Raw: long 1.90%, short -9.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | 1.76% | 0.27 | 0.25 |
| mid | 149% | -11.93% | -1.11 | 0.33 |
| high | -27% | 2.17% | 0.25 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -4.989% | 62.4% | 15 |
| APLS@2017-11-09 | APLS | 2.439% | -30.5% | 68 |
| SNAP@2017-03-02 | SNAP | -2.261% | 28.3% | 35 |
| RTRX@2014-01-10 | TVTX | -1.961% | 24.5% | 36 |
| LBIO@2015-02-26 | IOVA | -1.935% | 24.2% | 64 |
| SBNY@2004-03-23 |  | 1.896% | -23.7% | 26 |
| MORF@2019-06-27 | MORF | 1.868% | -23.4% | 11 |
| BTAI@2018-03-08 | BTAI | -1.654% | 20.7% | 34 |
| SIVB@2004-01-02 |  | 1.555% | -19.5% | 18 |
| NVCR@2015-10-02 | NVCR | -1.542% | 19.3% | 42 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.05223 | 198.9% | -10.3885% | 65.4% |  |
| 2023-09-25 | MORF@2019-06-27 | MORF | -0.08367 | -36.9% | 3.0885% | -19.4% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | -0.04877 | -61.8% | 3.0155% | -19.0% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | -0.05049 | 58.8% | -2.9697% | 18.7% |  |
| 2023-02-21 | RTRX@2014-01-10 | TVTX | -0.14999 | 19.5% | -2.9292% | 18.4% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.05124 | -55.0% | 2.8184% | -17.7% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.04834 | -55.0% | 2.6585% | -16.7% |  |
| 2023-12-28 | LBIO@2015-02-26 | IOVA | -0.13426 | 18.7% | -2.5070% | 15.8% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.03053 | 81.7% | -2.4940% | 15.7% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | -0.05073 | -47.1% | 2.3876% | -15.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.40 | -0.04 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **1,688**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
