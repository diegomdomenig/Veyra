# r2_pa5_two_level_resid__1530_l1_c4

PA5 with lambda 1, the partial day t and clusters of about 4 names.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.67** |
| Sharpe, gross, unsmoothed | 1.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.46 / 1.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.71 / 1.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 11% / -3% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 2.65 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 2.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.33 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.96 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -1.20 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 12.7% |
| cost-model cost a year | 3.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.33% / 0.94% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 41% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.67 | 1.43 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.67 | 1.43 |
| residual Sharpe after momentum and reversal | 1.46 | 1.27 |
| Sharpe, gross, returns clipped at ±30% | 1.71 | 1.47 |
| rank IC x 100 | 0.25 | 0.22 |
| IC t-stat | 2.65 | 2.30 |
| P&L t-stat, gross, unsmoothed | 4.33 | 3.81 |
| Sharpe, gross, best-net half-life | 1.37 | 1.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.19 |
| best-net half-life | 20 | 20 |
| style R² | 0.20 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.67 | **1.46** | 0.01 | 0.23 | 0.25 |
| unsmoothed (h0) | 1.67 | 1.46 | 0.01 | 0.23 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.15 | 0.01 | -0.08 | 0.05 | 0.17 | -0.24 | -0.30 | -0.08 | -0.15 | 0.09 | 0.15 | 0.09 | 0.12 | 0.02 | 0.20 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.96 | 1.67 | -5.17% | 7.84% | 62.2% |
| 2 | -1.26 | 1.39 | -2.18% | 4.33% | 34.3% |
| 5 | -0.62 | 1.42 | -1.05% | 3.19% | 25.3% |
| 10 | -0.19 | 1.43 | -0.32% | 2.45% | 19.4% |
| 20 | 0.25 | 1.37 | 0.41% | 1.61% | 12.7% |
| 40 | 0.00 | 0.94 | 0.00% | 1.28% | 10.2% |
| 60 | 0.12 | 0.85 | 0.21% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.01 | 0.01 | 0.02 | -0.00 | 0.02 | 0.04 | 0.08 | 0.04 | -0.01 | -0.01 | 0.01 | 0.04 | 0.06 | 0.09 | 0.03 | 0.08 | -0.04 | -0.15 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.08 | 2.94 | -3.08 | 2.94 | -3.08 | 1.88 | 0.46 |
| 2013 | 0.59 | 2.59 | -5.35 | 2.59 | -5.35 | 1.05 | -0.55 |
| 2014 | 0.18 | 0.23 | -5.80 | 0.23 | -5.80 | -0.65 | -2.05 |
| 2015 | 0.52 | 2.41 | -3.31 | 2.41 | -3.31 | -0.13 | -1.34 |
| 2016 | -0.18 | 0.57 | -4.99 | 0.57 | -4.99 | 2.22 | 1.06 |
| 2017 | 0.36 | 2.50 | -4.38 | 2.50 | -4.38 | 0.32 | -0.98 |
| 2018 | -0.58 | 0.03 | -6.25 | 0.03 | -6.25 | 1.31 | -0.07 |
| 2019 | 0.04 | 1.68 | -3.97 | 1.68 | -3.97 | 2.05 | 0.91 |
| 2020 | 0.46 | 2.43 | 0.16 | 2.43 | 0.16 | 2.84 | 2.15 |
| 2021 | 0.06 | 2.10 | -2.48 | 2.10 | -2.48 | 1.62 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.67

- Top 1% of name-days: 57% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.71 (return a year 2.90% against 2.92%).
- Against the market: long side 1.56% a year (Sharpe 0.89), short side 1.36% (Sharpe 0.81; positive = its names lagged the market); long share 54%. Raw: long 9.45%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 1.12% | 1.34 | 0.22 |
| mid | 31% | 0.91% | 0.91 | 0.33 |
| high | 30% | 0.89% | 0.88 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SAVE@2011-05-26 | SAVE | -0.055% | -1.9% | 2155 |
| UNFI@2004-01-02 | UNFI | 0.052% | 1.8% | 1281 |
| OSG@2004-01-02 | OSG | -0.047% | -1.6% | 210 |
| FII@2004-01-02 | FHI | -0.045% | -1.5% | 1689 |
| WLT@2004-01-02 | WLT | -0.045% | -1.5% | 627 |
| LRN@2007-12-13 | LRN | -0.044% | -1.5% | 1006 |
| WYNw@2006-07-19 | TNL | 0.043% | 1.5% | 2268 |
| NPTN@2011-02-02 | NPTN | -0.042% | -1.4% | 924 |
| SEDG@2015-03-26 | SEDG | 0.041% | 1.4% | 1319 |
| AEOS@2004-01-02 | AEO | 0.041% | 1.4% | 2040 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00278 | 87.0% | -0.2421% | -0.8% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00334 | 53.0% | 0.1768% | 0.6% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | 0.00280 | -62.8% | -0.1759% | -0.6% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00275 | -62.2% | -0.1711% | -0.6% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00294 | 57.0% | 0.1675% | 0.6% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.00241 | 69.1% | 0.1667% | 0.6% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00308 | 52.9% | 0.1631% | 0.6% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | -0.00267 | 59.1% | -0.1577% | -0.5% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | 0.00282 | 51.2% | 0.1447% | 0.5% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00218 | 66.0% | 0.1441% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.29 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **13,750**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
