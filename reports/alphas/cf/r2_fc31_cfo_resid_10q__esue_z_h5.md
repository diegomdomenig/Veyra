# r2_fc31_cfo_resid_10q__esue_z_h5

__esue_h5 with a winsorised z-score instead of rank.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.83 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.89 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 13% / 14% / 47% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 2.26 |
| IC t-stat (Newey-West, 10 lags) | 1.91 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0087 / 1.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.68% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 39% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.61 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.55 | 0.39 |
| residual Sharpe after momentum and reversal | 0.83 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.67 |
| rank IC x 100 | 0.38 | 0.30 |
| IC t-stat | 1.91 | 1.55 |
| P&L t-stat, gross, unsmoothed | 0.69 | 0.45 |
| Sharpe, gross, best-net half-life | 0.81 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.81 | **0.83** | 0.25 | 0.02 | 0.37 |
| unsmoothed (h0) | 0.55 | 0.52 | 0.09 | 0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.26 | -0.20 | 0.13 | 0.01 | -0.04 | -0.16 | 0.59 | 0.03 | 0.01 | 0.18 | -0.02 | 0.01 | 0.11 | 0.01 | 0.18 | 0.40 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | 0.55 | -2.76% | 4.37% | 34.7% |
| 2 | -0.74 | 0.15 | -2.33% | 2.67% | 21.2% |
| 5 | -0.11 | 0.64 | -0.32% | 1.97% | 15.7% |
| 10 | -0.36 | 0.34 | -0.90% | 1.56% | 12.4% |
| 20 | 0.13 | 0.42 | 0.37% | 0.56% | 4.4% |
| 40 | -0.12 | 0.10 | -0.40% | 0.47% | 3.8% |
| 60 | 0.48 | 0.81 | 1.00% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.27 | 0.23 | 0.31 | 0.11 | 0.13 | 0.30 | 0.39 | 0.22 | 0.13 | 0.16 | 0.22 | 0.28 | 0.33 | 0.29 | 0.25 | -0.06 | 0.00 | -0.06 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.26 | 0.72 | 0.40 | -0.58 | -2.00 | 0.72 | 0.40 |
| 2023 | 0.49 | 0.90 | 0.56 | 1.58 | 0.14 | 0.90 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.81

- Top 1% of name-days: 13% of the gross P&L (14% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.82% against 1.70%).
- Against the market: long side 1.01% a year (Sharpe 0.64), short side 0.68% (Sharpe 0.54; positive = its names lagged the market); long share 60%. Raw: long 1.89%, short -0.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.25% | 0.20 | 0.35 |
| mid | 62% | 1.05% | 0.95 | 0.32 |
| high | 23% | 0.40% | 0.38 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RNA@2020-06-12 | RNA | 0.431% | 25.3% | 210 |
| IMGN@2004-01-02 | IMGN | -0.274% | -16.1% | 206 |
| WOW@2017-05-25 | WOW | 0.177% | 10.4% | 332 |
| SMCI@2007-03-29 | SMCI | 0.177% | 10.4% | 332 |
| AVYA@2018-01-17 | AVYA | 0.159% | 9.4% | 104 |
| ESTA@2018-07-19 | ESTA | 0.157% | 9.2% | 209 |
| OII@2004-01-02 | OII | -0.149% | -8.8% | 356 |
| VTNR@2013-02-13 | VTNR | -0.138% | -8.1% | 329 |
| CELH@2017-05-24 | CELH | 0.131% | 7.7% | 501 |
| RMBS@2004-01-02 | RMBS | 0.130% | 7.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00335 | 135.8% | -0.4545% | -13.4% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00177 | 109.2% | 0.1930% | 5.7% |  |
| 2023-03-30 | RNA@2020-06-12 | RNA | -0.01145 | -16.8% | 0.1927% | 5.7% |  |
| 2023-03-06 | RNA@2020-06-12 | RNA | -0.02008 | -9.4% | 0.1881% | 5.6% |  |
| 2023-06-12 | KDNY@2020-10-06 | KDNY | -0.00311 | 58.3% | -0.1813% | -5.4% |  |
| 2022-02-15 | AOSL@2010-04-29 | AOSL | -0.01201 | 14.0% | -0.1682% | -5.0% |  |
| 2022-05-09 | LXU@2004-01-02 | LXU | 0.01634 | -9.3% | -0.1524% | -4.5% |  |
| 2023-04-27 | RNA@2020-06-12 | RNA | -0.00890 | -16.1% | 0.1431% | 4.2% |  |
| 2023-10-11 | SILK@2019-04-04 | SILK | 0.00282 | -49.0% | -0.1384% | -4.1% |  |
| 2022-05-13 | LXU@2004-01-02 | LXU | 0.01458 | 9.1% | 0.1333% | 3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: -57% of the gross P&L (22% of the absolute contributions); top 10 names: -69%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.11% against 1.72%).
- Against the market: long side 2.06% a year (Sharpe 0.70), short side -0.36% (Sharpe -0.13; positive = its names lagged the market); long share 121%. Raw: long 3.92%, short -2.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 125% | 2.14% | 1.01 | 0.11 |
| mid | 7% | 0.11% | 0.06 | 0.12 |
| high | -31% | -0.53% | -0.27 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | -0.729% | -42.5% | 26 |
| IMGN@2004-01-02 | IMGN | -0.672% | -39.2% | 20 |
| ARCT@2017-11-16 | ARCT | 0.552% | 32.2% | 34 |
| GIII@2004-01-02 | GIII | 0.550% | 32.1% | 20 |
| COUP@2016-10-06 | COUP | -0.534% | -31.1% | 7 |
| MDB@2017-10-19 | MDB | 0.469% | 27.3% | 26 |
| PD@2019-04-11 | PD | 0.463% | 27.0% | 25 |
| DOCU@2018-04-27 | DOCU | -0.432% | -25.2% | 14 |
| PVH@2004-01-02 | PVH | -0.431% | -25.1% | 15 |
| GME@2004-01-02 | GME | -0.415% | -24.2% | 23 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.01034 | 135.8% | -1.4037% | -41.1% |  |
| 2023-03-31 | ARCT@2017-11-16 | ARCT | 0.06878 | 16.1% | 1.1097% | 32.5% |  |
| 2023-12-13 | ZUO@2018-04-12 | ZUO | -0.09890 | 7.0% | -0.6930% | -20.3% |  |
| 2022-09-13 | GIII@2004-01-02 | GIII | -0.06164 | -10.2% | 0.6293% | 18.4% |  |
| 2023-03-31 | SNOW@2020-09-16 | SNOW | 0.06982 | 8.6% | 0.5984% | 17.5% |  |
| 2023-11-17 | EBIX@2004-01-02 | EBIX | -0.04942 | 11.5% | -0.5670% | -16.6% |  |
| 2022-06-09 | OKTA@2017-04-07 | OKTA | -0.07656 | -7.1% | 0.5446% | 16.0% |  |
| 2022-12-09 | GME@2004-01-02 | GME | 0.06098 | -8.7% | -0.5313% | -15.6% |  |
| 2022-10-27 | QSII@2004-01-02 | NXGN | 0.06375 | -8.3% | -0.5287% | -15.5% |  |
| 2023-06-09 | SMTC@2004-01-02 | SMTC | -0.05651 | -9.0% | 0.5094% | 14.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.74 | 0.16 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **5,552**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
