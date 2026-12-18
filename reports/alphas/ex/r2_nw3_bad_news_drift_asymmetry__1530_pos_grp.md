# r2_nw3_bad_news_drift_asymmetry__1530_pos_grp

[1530] positive leg on offering, financing, legal, asset-sale or management articles only (groups picked from the ex event study, where good moves reverted), against every other name at 0.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.41 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.53 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -173% / 36% / 0% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.33 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0070 / 1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / 0.43% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 39% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.41 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.40 | 0.40 |
| residual Sharpe after momentum and reversal | 0.41 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.41 |
| rank IC x 100 | 0.08 | 0.11 |
| IC t-stat | 0.33 | 0.64 |
| P&L t-stat, gross, unsmoothed | 1.30 | 1.28 |
| Sharpe, gross, best-net half-life | 0.33 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.01 |
| best-net half-life | 40 | 40 |
| style R² | 0.06 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.50 | **0.41** | 0.01 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.40 | 0.33 | 0.01 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.08 | -0.03 | 0.11 | -0.14 | 0.00 | 0.03 | -0.08 | 0.02 | 0.02 | -0.00 | -0.04 | 0.07 | -0.04 | -0.02 | 0.06 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.40 | -1.20% | 1.81% | 14.3% |
| 2 | -0.20 | 0.50 | -0.33% | 1.05% | 8.3% |
| 5 | -0.26 | 0.34 | -0.42% | 0.83% | 6.6% |
| 10 | -0.23 | 0.27 | -0.36% | 0.64% | 5.1% |
| 20 | -0.26 | 0.14 | -0.41% | 0.47% | 3.7% |
| 40 | -0.03 | 0.33 | -0.04% | 0.39% | 3.1% |
| 60 | -0.38 | -0.03 | -0.59% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.12 | 0.32 | 0.16 | 0.18 | 0.16 | -0.13 | -0.08 | 0.07 | -0.06 | -0.08 | -0.13 | -0.26 | -0.07 | -0.11 | -0.21 | -0.11 | 0.06 | -0.01 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 1.13 | 0.19 | 0.80 | -0.69 | -0.12 | -0.56 |
| 2013 | -0.43 | 1.03 | -0.14 | 0.49 | -0.97 | -1.78 | -2.25 |
| 2014 | 0.66 | 3.05 | 1.96 | 3.62 | 2.04 | 1.81 | 1.25 |
| 2015 | -0.39 | -0.29 | -1.24 | -1.67 | -3.37 | 0.66 | 0.21 |
| 2016 | 0.50 | 0.05 | -0.63 | -0.11 | -1.25 | -0.00 | -0.37 |
| 2017 | -2.49 | 0.71 | 0.11 | -1.71 | -2.42 | 1.35 | 0.95 |
| 2018 | 0.89 | 0.86 | 0.35 | 1.35 | 0.56 | 1.87 | 1.53 |
| 2019 | -5.02 | -0.57 | -1.03 | 0.19 | -0.66 | 0.95 | 0.69 |
| 2020 | 1.08 | -1.01 | -1.20 | -0.28 | -0.67 | -0.99 | -1.25 |
| 2021 | 2.06 | -0.58 | -0.85 | -0.94 | -1.71 | -0.88 | -1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.50

- Top 1% of name-days: -173% of the gross P&L (36% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.85% against 0.84%).
- Against the market: long side 0.38% a year (Sharpe 0.40), short side 0.44% (Sharpe 0.24; positive = its names lagged the market); long share 46%. Raw: long 2.88%, short -2.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.10% | 0.10 | 0.09 |
| mid | 73% | 0.61% | 0.55 | 0.13 |
| high | 16% | 0.13% | 0.10 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VHC@2007-12-26 | VHC | 0.079% | 9.4% | 771 |
| AVII@2004-01-02 | SRPT | -0.069% | -8.2% | 1035 |
| LAUR@2017-02-01 | LAUR | 0.063% | 7.5% | 95 |
| SOLR@2008-07-24 |  | 0.063% | 7.5% | 450 |
| CHEF@2011-07-28 | CHEF | -0.062% | -7.4% | 95 |
| CCw@2015-06-19 | CC | -0.062% | -7.4% | 222 |
| CVNA@2017-04-28 | CVNA | -0.061% | -7.3% | 119 |
| OMER@2009-10-08 | OMER | 0.060% | 7.2% | 464 |
| NE@2004-01-02 | NE | -0.059% | -7.1% | 1041 |
| GME@2004-01-02 | GME | 0.052% | 6.2% | 1139 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.01512 | 73.9% | -1.1170% | -13.4% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01180 | -51.5% | 0.6071% | 7.3% |  |
| 2020-03-24 | ERI@2014-09-22 | ERI | -0.01361 | 44.2% | -0.6008% | -7.2% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | -0.01385 | 43.3% | -0.5998% | -7.2% |  |
| 2020-03-24 | DXC@2017-04-03 | DXC | -0.01322 | 40.2% | -0.5317% | -6.4% |  |
| 2016-05-20 | IOC@2004-09-08 | IOC | -0.01345 | 37.7% | -0.5064% | -6.1% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00843 | -55.0% | 0.4636% | 5.6% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | -0.01253 | 35.8% | -0.4488% | -5.4% |  |
| 2015-02-06 | RENT@2004-01-02 | RENT | -0.01446 | -29.7% | 0.4293% | 5.1% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | -0.00749 | 55.2% | -0.4134% | -5.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: -72% of the gross P&L (40% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.67% against 0.70%).
- Against the market: long side 0.14% a year (Sharpe 0.17), short side 0.54% (Sharpe 0.28; positive = its names lagged the market); long share 21%. Raw: long 1.23%, short -0.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.28% | 0.30 | 0.08 |
| mid | 57% | 0.40% | 0.36 | 0.11 |
| high | 3% | 0.02% | 0.02 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.133% | 19.0% | 413 |
| VHC@2007-12-26 | VHC | 0.093% | 13.3% | 711 |
| CCw@2015-06-19 | CC | -0.092% | -13.2% | 133 |
| MBI@2004-01-02 | MBI | -0.082% | -11.8% | 992 |
| PCG@2004-01-02 | PCG | 0.078% | 11.2% | 992 |
| DXC@2017-04-03 | DXC | 0.078% | 11.2% | 74 |
| GLNG@2004-01-02 | GLNG | 0.074% | 10.5% | 992 |
| BLI@2004-01-02 | BIG | 0.072% | 10.4% | 992 |
| CVNA@2017-04-28 | CVNA | -0.069% | -9.9% | 74 |
| ERI@2014-09-22 | CZR | 0.065% | 9.3% | 99 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.01512 | 73.9% | -1.1170% | -16.0% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01208 | -55.0% | 0.6646% | 9.5% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01225 | -51.5% | 0.6305% | 9.0% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | -0.01377 | 43.3% | -0.5964% | -8.5% |  |
| 2013-05-06 | MBI@2004-01-02 | MBI | -0.01189 | 45.4% | -0.5395% | -7.7% |  |
| 2020-03-12 | ERI@2014-09-22 | ERI | -0.01318 | -37.5% | 0.4942% | 7.1% |  |
| 2016-05-20 | IOC@2004-09-08 | IOC | -0.01284 | 37.7% | -0.4837% | -6.9% |  |
| 2016-12-23 | PTLA@2013-05-22 | PTLA | -0.01401 | 33.8% | -0.4735% | -6.8% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00911 | -51.9% | 0.4723% | 6.8% |  |
| 2015-02-06 | RENT@2004-01-02 | RENT | -0.01471 | -29.7% | 0.4366% | 6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.15 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **35,660**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
