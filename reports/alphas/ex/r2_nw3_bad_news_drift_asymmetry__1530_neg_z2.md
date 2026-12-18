# r2_nw3_bad_news_drift_asymmetry__1530_neg_z2

[1530] negative leg with z1530[t] <= -2, against every other name at 0.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.11** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.07 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.08 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 804% / 25% / 326% |
| rank IC (1 session ahead), mean | -0.0053 |
| IC information ratio, annualised | -0.93 |
| IC t-stat (Newey-West, 10 lags) | -1.42 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0106 / 1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.43 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.30% / 0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 23% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.11 | -0.02 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.13 | -0.02 |
| residual Sharpe after momentum and reversal | -0.07 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | -0.08 | 0.02 |
| rank IC x 100 | -0.53 | -0.33 |
| IC t-stat | -1.42 | -1.04 |
| P&L t-stat, gross, unsmoothed | -0.43 | -0.08 |
| Sharpe, gross, best-net half-life | -0.11 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.30 |
| best-net half-life | 40 | 40 |
| style R² | 0.07 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.11 | **-0.07** | 0.07 | -0.07 | 0.04 |
| unsmoothed (h0) | -0.13 | 0.15 | -0.02 | -0.18 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.03 | 0.06 | 0.08 | -0.10 | -0.12 | 0.16 | 0.09 | 0.05 | 0.02 | -0.06 | -0.06 | -0.07 | -0.08 | 0.01 | 0.07 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | -0.13 | -1.77% | 1.44% | 11.4% |
| 2 | -0.89 | -0.36 | -1.85% | 1.02% | 8.1% |
| 5 | -0.77 | -0.32 | -1.66% | 0.86% | 6.8% |
| 10 | -0.54 | -0.15 | -1.20% | 0.73% | 5.8% |
| 20 | -0.60 | -0.26 | -1.31% | 0.55% | 4.3% |
| 40 | -0.45 | -0.11 | -0.91% | 0.45% | 3.6% |
| 60 | -0.52 | -0.20 | -1.01% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.53 | -0.80 | -0.84 | -0.76 | -0.71 | -0.34 | -0.22 | -0.14 | -0.09 | -0.03 | 0.02 | 0.51 | 0.25 | 0.07 | -0.12 | -0.19 | -0.17 | 0.12 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.51 | -0.05 | -0.52 | 1.11 | -0.06 | -0.05 | -0.52 |
| 2013 | -1.70 | -0.97 | -1.42 | 0.72 | -0.27 | -0.97 | -1.42 |
| 2014 | -0.30 | -0.83 | -1.16 | -1.40 | -2.59 | -0.83 | -1.16 |
| 2015 | 2.35 | 0.43 | 0.09 | 0.07 | -0.52 | 0.43 | 0.09 |
| 2016 | -2.07 | -1.47 | -1.86 | -0.65 | -1.64 | -1.47 | -1.86 |
| 2017 | -0.53 | 0.89 | 0.50 | -0.45 | -1.38 | 0.89 | 0.50 |
| 2018 | 0.22 | -0.35 | -0.73 | 0.36 | -0.52 | -0.35 | -0.73 |
| 2019 | -2.58 | -0.96 | -1.27 | -1.03 | -1.52 | -0.96 | -1.27 |
| 2020 | 0.49 | 1.31 | 1.07 | 0.10 | -0.15 | 1.31 | 1.07 |
| 2021 | 0.10 | 0.02 | -0.27 | 0.25 | -0.44 | 0.02 | -0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.11

- Top 1% of name-days: 804% of the gross P&L (25% of the absolute contributions); top 10 names: 326%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.16% against -0.23%).
- Against the market: long side -0.30% a year (Sharpe -0.26), short side 0.05% (Sharpe 0.02; positive = its names lagged the market); long share 119%. Raw: long 6.54%, short -6.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -58% | 0.13% | 0.11 | 0.24 |
| mid | 208% | -0.47% | -0.36 | 0.30 |
| high | -50% | 0.11% | 0.09 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.191% | 84.6% | 1785 |
| TSLA@2010-06-29 | TSLA | -0.136% | 60.1% | 2355 |
| CDLX@2018-02-09 | CDLX | -0.126% | 55.9% | 468 |
| VNCE@2013-11-22 | VNCE | 0.121% | -53.5% | 152 |
| CCw@2015-06-19 | CC | -0.117% | 51.9% | 1252 |
| SRNE@2013-10-25 | SRNE | -0.111% | 49.3% | 632 |
| OAS@2010-06-17 | OAS | -0.088% | 39.1% | 1860 |
| HP@2004-01-02 | HP | -0.081% | 35.9% | 2355 |
| YELP@2012-03-02 | YELP | -0.074% | 32.6% | 2057 |
| MWK@2019-06-12 | ATER | 0.068% | -30.2% | 52 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00429 | 295.4% | -1.2685% | 56.2% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | -0.01385 | 42.9% | -0.5940% | 26.3% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.01075 | 51.3% | -0.5513% | 24.4% |  |
| 2015-09-04 | VNCE@2013-11-22 | VNCE | -0.01265 | -43.5% | 0.5501% | -24.4% |  |
| 2018-07-02 | MDXG@2013-04-25 | MDXG | -0.01421 | -38.5% | 0.5471% | -24.2% |  |
| 2014-09-29 | ATHL@2013-08-02 | ATHL | -0.02064 | 24.8% | -0.5120% | 22.7% |  |
| 2017-12-28 | TACX@2004-01-27 | HMNY | -0.01689 | 28.0% | -0.4732% | 21.0% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00679 | 69.6% | -0.4728% | 20.9% |  |
| 2019-12-05 | SAGE@2014-07-18 | SAGE | -0.00729 | -59.7% | 0.4348% | -19.3% |  |
| 2019-08-09 | TRUE@2014-05-16 | TRUE | -0.01502 | -27.0% | 0.4050% | -17.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.13

- Top 1% of name-days: 208% of the gross P&L (44% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.03% against -0.27%).
- Against the market: long side -0.19% a year (Sharpe -0.22), short side -0.09% (Sharpe -0.04; positive = its names lagged the market); long share 68%. Raw: long 0.44%, short -0.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -91% | 0.24% | 0.24 | 0.06 |
| mid | 78% | -0.21% | -0.16 | 0.07 |
| high | 113% | -0.30% | -0.21 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 | IMMU | -0.154% | 57.7% | 183 |
| AVII@2004-01-02 | SRPT | -0.113% | 42.6% | 550 |
| AER@2006-11-21 | AER | 0.102% | -38.5% | 580 |
| PLSE@2016-05-18 | PLSE | -0.101% | 37.9% | 74 |
| TSLA@2010-06-29 | TSLA | -0.090% | 33.8% | 580 |
| USFD@2016-05-26 | USFD | 0.090% | -33.8% | 228 |
| UNFI@2004-01-02 | UNFI | 0.085% | -32.1% | 580 |
| ATRA@2014-10-16 | ATRA | -0.084% | 31.5% | 364 |
| AQUA@2017-11-02 | AQUA | 0.078% | -29.3% | 138 |
| VRX@2004-01-02 | BHC | 0.075% | -28.4% | 580 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.01237 | 99.8% | -1.2347% | 46.5% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.01514 | 73.9% | -1.1184% | 42.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01357 | 74.6% | -1.0121% | 38.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00715 | 124.5% | -0.8905% | 33.5% |  |
| 2016-10-06 | ALNY@2004-05-28 | ALNY | -0.01557 | -48.5% | 0.7551% | -28.4% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.01381 | 51.2% | -0.7076% | 26.6% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | -0.01307 | -52.4% | 0.6842% | -25.7% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.01487 | 45.9% | -0.6824% | 25.7% |  |
| 2021-12-09 | RETA@2016-05-26 | RETA | -0.01350 | -46.5% | 0.6281% | -23.6% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.01115 | 51.7% | -0.5767% | 21.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.91 | -0.66 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **33,630**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
