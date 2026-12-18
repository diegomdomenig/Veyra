# r2_nw2_news_day_continuation__news_z2_h10

Any NEWS day (not earnings), |z[k]| >= 2, decayed over 10 sessions.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.68 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 189% / 47% / 4% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.18 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -2.81 |
| annual return, net of 5 bps | -2.04% |
| daily turnover | 26.4% |
| cost-model cost a year | 14.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 1.11% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.37 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.29 | 0.35 |
| residual Sharpe after momentum and reversal | 0.68 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.37 |
| rank IC x 100 | 0.01 | 0.01 |
| IC t-stat | 0.18 | 0.23 |
| P&L t-stat, gross, unsmoothed | 0.97 | 1.18 |
| Sharpe, gross, best-net half-life | 0.32 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.26 |
| best-net half-life | 2 | 2 |
| style R² | 0.18 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.32 | **0.68** | 0.07 | -0.52 | 0.17 |
| unsmoothed (h0) | 0.29 | 0.67 | 0.04 | -0.69 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.21 | -0.18 | -0.03 | 0.02 | -0.00 | -0.11 | 0.06 | 0.40 | -0.04 | 0.12 | -0.05 | -0.10 | -0.04 | -0.06 | -0.03 | 0.18 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | 0.29 | -4.56% | 6.07% | 48.2% |
| 2 | -0.43 | 0.32 | -2.04% | 3.32% | 26.4% |
| 5 | -0.57 | 0.07 | -2.12% | 2.15% | 17.1% |
| 10 | -0.71 | -0.16 | -2.16% | 1.42% | 11.3% |
| 20 | -0.72 | -0.26 | -1.85% | 0.92% | 7.3% |
| 40 | -0.69 | -0.30 | -1.59% | 0.64% | 5.1% |
| 60 | -0.65 | -0.30 | -1.46% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.01 | -0.02 | -0.05 | -0.07 | -0.10 | -0.06 | -0.05 | -0.02 | -0.06 | -0.09 | -0.07 | -0.08 | -0.08 | -0.09 | -0.04 | -0.09 | -0.10 | -0.14 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 1.69 | 0.76 | 1.02 | -0.23 | 1.69 | 0.76 |
| 2013 | 0.24 | 1.60 | 0.43 | 1.47 | -0.13 | 1.60 | 0.43 |
| 2014 | 0.10 | 0.29 | -0.73 | 1.59 | 0.15 | 0.29 | -0.73 |
| 2015 | 0.02 | 0.39 | -0.56 | -0.40 | -1.70 | 0.39 | -0.56 |
| 2016 | -0.24 | 0.11 | -0.68 | 0.27 | -0.84 | 0.11 | -0.68 |
| 2017 | -0.27 | 1.09 | 0.24 | 0.97 | -0.17 | 1.09 | 0.24 |
| 2018 | -0.26 | -0.52 | -1.44 | -0.80 | -2.17 | -0.52 | -1.44 |
| 2019 | 0.02 | 0.58 | -0.14 | 0.41 | -0.66 | 0.58 | -0.14 |
| 2020 | -0.04 | -0.67 | -1.14 | -0.60 | -1.25 | -0.67 | -1.14 |
| 2021 | 0.09 | 0.16 | -0.42 | 0.24 | -0.51 | 0.16 | -0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.32

- Top 1% of name-days: 189% of the gross P&L (47% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.50% against 1.53%).
- Against the market: long side 0.40% a year (Sharpe 0.10), short side 1.11% (Sharpe 0.28; positive = its names lagged the market); long share 26%. Raw: long 8.27%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 98% | 1.50% | 0.60 | 0.25 |
| mid | 85% | 1.30% | 0.43 | 0.33 |
| high | -82% | -1.26% | -0.46 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.233% | 15.2% | 753 |
| ITCI@2014-01-31 | ITCI | -0.187% | -12.2% | 1391 |
| TGTX@2013-05-30 | TGTX | 0.175% | 11.4% | 1199 |
| PTIE@2004-01-02 | SAVA | -0.166% | -10.9% | 134 |
| HRTX@2014-01-23 | HRTX | -0.155% | -10.1% | 1579 |
| MRTX@2013-07-15 | MRTX | 0.148% | 9.7% | 966 |
| COTY@2013-06-13 | COTY | 0.144% | 9.4% | 1447 |
| CYRX@2015-07-24 | CYRX | 0.136% | 8.9% | 496 |
| SGMO@2004-01-02 | SGMO | -0.133% | -8.7% | 1774 |
| AGIO@2013-07-24 | AGIO | -0.133% | -8.7% | 1828 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.03022 | -61.9% | 1.8723% | 12.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.01309 | 96.0% | -1.2561% | -8.2% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | -0.02430 | -49.5% | 1.2019% | 7.9% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | 0.03499 | 27.9% | 0.9777% | 6.4% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.01850 | 51.7% | 0.9559% | 6.2% |  |
| 2020-01-07 | APA@2004-01-02 | APA | 0.03552 | 26.8% | 0.9517% | 6.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00975 | 87.0% | -0.8484% | -5.5% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.01627 | 51.7% | -0.8415% | -5.5% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.01453 | 57.0% | 0.8280% | 5.4% |  |
| 2015-05-15 | NYLD@2013-07-17 | NYLD | -0.01607 | -48.8% | 0.7845% | 5.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: -23% of the gross P&L (15% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.92% against 1.76%).
- Against the market: long side 0.30% a year (Sharpe 0.06), short side 1.45% (Sharpe 0.30; positive = its names lagged the market); long share 17%. Raw: long 8.17%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.64% | 0.20 | 0.25 |
| mid | 121% | 2.13% | 0.55 | 0.33 |
| high | -57% | -1.01% | -0.29 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.377% | 21.4% | 96 |
| HRTX@2014-01-23 | HRTX | -0.311% | -17.7% | 194 |
| CYRX@2015-07-24 | CYRX | 0.302% | 17.2% | 45 |
| PTIE@2004-01-02 | SAVA | -0.263% | -14.9% | 59 |
| ITCI@2014-01-31 | ITCI | -0.221% | -12.6% | 136 |
| NVAX@2004-01-02 | NVAX | -0.219% | -12.4% | 207 |
| GME@2004-01-02 | GME | -0.204% | -11.6% | 103 |
| GBT@2015-08-12 | GBT | -0.185% | -10.5% | 273 |
| XENT@2014-07-24 | XENT | -0.175% | -10.0% | 139 |
| TLRY@2018-07-19 | TLRY | -0.170% | -9.7% | 86 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.05617 | -61.9% | 3.4795% | 19.8% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | 0.07167 | 27.9% | 2.0028% | 11.4% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02045 | 77.5% | -1.5855% | -9.0% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.02448 | 57.0% | 1.3953% | 7.9% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.04316 | -28.7% | -1.2407% | -7.1% |  |
| 2020-01-07 | APA@2004-01-02 | APA | 0.04574 | 26.8% | 1.2254% | 7.0% |  |
| 2021-05-03 | NABI@2004-01-02 | VXRT | 0.04783 | -25.6% | -1.2247% | -7.0% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.02312 | 51.7% | 1.1947% | 6.8% |  |
| 2020-06-22 | SONO@2018-08-02 | SONO | -0.06642 | 17.8% | -1.1822% | -6.7% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.03007 | -38.4% | -1.1546% | -6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | -0.01 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **24,446**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
