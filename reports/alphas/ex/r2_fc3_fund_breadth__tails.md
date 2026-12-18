# r2_fc3_fund_breadth__tails

The main score where breadth is extreme (share >= 0.8 or <= 0.2) only (names outside at 0).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.05 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.29 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -231% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.61 |
| IC t-stat (Newey-West, 10 lags) | 4.83 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0085 / 5.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / -0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.26 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.29 | 0.25 |
| residual Sharpe after momentum and reversal | 0.05 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.26 |
| rank IC x 100 | 0.35 | 0.37 |
| IC t-stat | 4.83 | 4.59 |
| P&L t-stat, gross, unsmoothed | 0.88 | 0.76 |
| Sharpe, gross, best-net half-life | 0.25 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.50 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.29 | **0.05** | 0.46 | 0.00 | 0.43 |
| unsmoothed (h0) | 0.29 | 0.05 | 0.46 | 0.00 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.17 | 0.05 | 0.04 | -0.02 | -0.01 | 0.57 | -0.03 | 0.29 | 0.16 | -0.28 | -0.28 | -0.14 | -0.15 | 0.46 | 0.50 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.29 | -0.12% | 0.78% | 6.2% |
| 2 | -0.13 | 0.16 | -0.40% | 0.63% | 5.0% |
| 5 | -0.15 | 0.12 | -0.45% | 0.57% | 4.5% |
| 10 | -0.13 | 0.13 | -0.39% | 0.52% | 4.1% |
| 20 | -0.08 | 0.16 | -0.24% | 0.45% | 3.6% |
| 40 | -0.02 | 0.22 | -0.06% | 0.38% | 3.0% |
| 60 | 0.02 | 0.25 | 0.04% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.31 | 0.30 | 0.31 | 0.31 | 0.32 | 0.31 | 0.30 | 0.30 | 0.30 | 0.28 | 0.29 | 0.29 | 0.28 | 0.28 | 0.28 | 0.27 | 0.26 | 0.27 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 0.23 | -0.19 | 0.23 | -0.19 | 0.27 | -0.02 |
| 2013 | 0.30 | 0.80 | 0.33 | 0.80 | 0.33 | 0.43 | 0.09 |
| 2014 | 0.35 | 1.29 | 0.80 | 1.29 | 0.80 | 2.41 | 2.06 |
| 2015 | 0.73 | 1.20 | 0.88 | 1.20 | 0.88 | 0.73 | 0.49 |
| 2016 | -0.02 | -2.11 | -2.44 | -2.11 | -2.44 | -1.42 | -1.64 |
| 2017 | 0.93 | 2.75 | 2.41 | 2.75 | 2.41 | 1.89 | 1.68 |
| 2018 | -0.05 | -0.89 | -1.29 | -0.89 | -1.29 | -0.26 | -0.53 |
| 2019 | -0.00 | -0.16 | -0.49 | -0.16 | -0.49 | -1.40 | -1.67 |
| 2020 | 0.27 | -0.41 | -0.61 | -0.41 | -0.61 | -0.43 | -0.60 |
| 2021 | 0.51 | 1.54 | 1.16 | 1.54 | 1.16 | 1.47 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.29

- Top 1% of name-days: -231% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.91% against 0.91%).
- Against the market: long side 1.02% a year (Sharpe 0.42), short side -0.15% (Sharpe -0.07; positive = its names lagged the market); long share 117%. Raw: long 8.91%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.29% | 0.17 | 0.33 |
| mid | 13% | 0.11% | 0.07 | 0.33 |
| high | 55% | 0.50% | 0.31 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FTK@2005-07-27 | FTK | -0.088% | -9.7% | 732 |
| TSLA@2010-06-29 | TSLA | 0.087% | 9.6% | 1449 |
| SOLR@2008-07-24 |  | 0.087% | 9.6% | 292 |
| UAUA@2006-02-02 | UAL | -0.085% | -9.4% | 1536 |
| DOMO@2018-06-29 | DOMO | 0.078% | 8.6% | 619 |
| SPWRA@2008-09-30 | SPWR | 0.075% | 8.2% | 1107 |
| ARWR@2004-09-03 | ARWR | -0.075% | -8.2% | 962 |
| GEVA@2011-11-04 |  | -0.074% | -8.1% | 313 |
| IMGN@2004-01-02 | IMGN | 0.074% | 8.1% | 746 |
| ATRO@2004-01-02 | ATRO | -0.069% | -7.6% | 979 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00326 | 172.2% | 0.5608% | 6.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00529 | 88.3% | 0.4673% | 5.2% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00474 | 92.8% | -0.4395% | -4.9% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00565 | 74.6% | 0.4216% | 4.7% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00579 | 69.6% | 0.4035% | 4.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00426 | -92.8% | 0.3951% | 4.4% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00343 | 112.2% | -0.3849% | -4.3% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00514 | 72.4% | -0.3723% | -4.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00301 | 112.4% | -0.3382% | -3.7% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00524 | 63.2% | 0.3311% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.31 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **20,568**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
