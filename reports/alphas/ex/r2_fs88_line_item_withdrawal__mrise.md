# r2_fs88_line_item_withdrawal__mrise

The main score only for event firms whose operating margin rose.

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.02** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.03 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.04 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6683% / 44% / -2892% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.36 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.25 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -0.33% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 81% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | 0.07 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.07 | -0.01 |
| residual Sharpe after momentum and reversal | 0.03 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | 0.07 |
| rank IC x 100 | 0.30 | 0.15 |
| IC t-stat | 1.36 | 0.77 |
| P&L t-stat, gross, unsmoothed | -0.25 | -0.03 |
| Sharpe, gross, best-net half-life | 0.02 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.10 |
| best-net half-life | 10 | 5 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.02 | **0.03** | 0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | -0.07 | -0.06 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | 0.06 | -0.02 | -0.02 | 0.04 | 0.01 | 0.01 | 0.01 | -0.02 | 0.04 | -0.02 | -0.07 | 0.02 | -0.04 | 0.02 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | -0.07 | -1.02% | 0.60% | 4.8% |
| 2 | -0.26 | -0.05 | -0.79% | 0.44% | 3.5% |
| 5 | -0.18 | 0.02 | -0.53% | 0.38% | 3.0% |
| 10 | -0.18 | 0.02 | -0.50% | 0.35% | 2.7% |
| 20 | -0.21 | -0.01 | -0.55% | 0.31% | 2.5% |
| 40 | -0.25 | -0.05 | -0.58% | 0.28% | 2.2% |
| 60 | -0.28 | -0.07 | -0.61% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.35 | 0.38 | 0.33 | 0.30 | 0.31 | 0.34 | 0.31 | 0.29 | 0.30 | 0.32 | 0.29 | 0.32 | 0.36 | 0.38 | 0.39 | 0.40 | 0.39 | 0.40 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.38 | -0.84 | -0.97 | -0.17 | -0.45 | -0.86 | -0.99 |
| 2014 | 0.40 | -0.86 | -1.10 | -1.26 | -1.56 | -0.90 | -1.14 |
| 2015 | -0.30 | 0.13 | -0.09 | 0.14 | -0.17 | 0.18 | -0.03 |
| 2016 | -1.33 | -0.16 | -0.36 | -0.36 | -0.66 | -0.05 | -0.24 |
| 2017 | 1.66 | 0.37 | 0.13 | 0.50 | 0.16 | 0.32 | 0.07 |
| 2018 | 0.97 | 0.04 | -0.20 | -0.14 | -0.43 | 0.25 | 0.02 |
| 2019 | 0.92 | 1.74 | 1.51 | 1.67 | 1.37 | 1.46 | 1.24 |
| 2020 | 0.81 | -0.68 | -0.86 | -0.94 | -1.17 | -0.69 | -0.87 |
| 2021 | -0.54 | 0.11 | -0.12 | 0.11 | -0.18 | 0.11 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.02

- Top 1% of name-days: -6683% of the gross P&L (44% of the absolute contributions); top 10 names: -2892%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.10% against 0.06%).
- Against the market: long side 0.38% a year (Sharpe 0.24), short side -0.30% (Sharpe -0.10; positive = its names lagged the market); long share 506%. Raw: long 6.01%, short -5.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -544% | -0.32% | -0.17 | 0.22 |
| mid | 552% | 0.32% | 0.14 | 0.27 |
| high | 93% | 0.05% | 0.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMI@2004-01-02 | OMI | -0.311% | -534.7% | 1904 |
| SYNA@2004-01-02 | SYNA | -0.289% | -495.9% | 2054 |
| INSP@2004-01-02 | BCOR | -0.230% | -394.5% | 2054 |
| REGI@2012-01-19 | REGI | -0.193% | -331.3% | 2054 |
| TPX@2004-01-02 | TPX | -0.177% | -303.7% | 2054 |
| LOGI@2004-01-02 | LOGI | -0.174% | -299.6% | 2054 |
| SGMS@2004-01-02 | SGMS | -0.161% | -276.7% | 2054 |
| CROX@2006-02-08 | CROX | -0.150% | -257.8% | 2054 |
| VRA@2010-10-21 | VRA | 0.149% | 255.9% | 1612 |
| PBYI@2012-10-19 | PBYI | -0.148% | -254.0% | 1951 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.01244 | 81.4% | -1.0119% | -174.0% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | -0.02653 | 37.7% | -0.9994% | -171.8% |  |
| 2016-01-20 | SYNA@2004-01-02 | SYNA | -0.03755 | 26.6% | -0.9986% | -171.7% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | -0.01923 | 47.3% | -0.9090% | -156.3% |  |
| 2020-02-04 | PBYI@2012-10-19 | PBYI | -0.02626 | 31.6% | -0.8295% | -142.6% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.01393 | 59.3% | -0.8263% | -142.1% |  |
| 2016-01-27 | LCI@2004-01-02 | LCI | -0.03846 | -21.1% | 0.8124% | 139.7% |  |
| 2018-02-06 | LITE@2015-08-04 | LITE | -0.03566 | 21.2% | -0.7577% | -130.3% |  |
| 2019-12-06 | GCO@2004-01-02 | GCO | -0.02323 | 32.3% | -0.7497% | -128.9% |  |
| 2018-11-12 | LITE@2015-08-04 | LITE | -0.02210 | -33.0% | 0.7288% | 125.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: 1909% of the gross P&L (45% of the absolute contributions); top 10 names: 767%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.11% against -0.21%).
- Against the market: long side 0.32% a year (Sharpe 0.20), short side -0.51% (Sharpe -0.15; positive = its names lagged the market); long share -166%. Raw: long 5.86%, short -6.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 192% | -0.41% | -0.21 | 0.22 |
| mid | -54% | 0.11% | 0.05 | 0.27 |
| high | -38% | 0.08% | 0.04 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMI@2004-01-02 | OMI | -0.295% | 138.2% | 1894 |
| SYNA@2004-01-02 | SYNA | -0.276% | 129.3% | 2044 |
| INSP@2004-01-02 | BCOR | -0.216% | 101.4% | 2044 |
| REGI@2012-01-19 | REGI | -0.191% | 89.7% | 2044 |
| LOGI@2004-01-02 | LOGI | -0.176% | 82.7% | 2044 |
| TPX@2004-01-02 | TPX | -0.167% | 78.2% | 2044 |
| GSM@2009-07-30 | GSM | 0.161% | -75.5% | 1269 |
| PBYI@2012-10-19 | PBYI | -0.161% | 75.3% | 1942 |
| LRN@2007-12-13 | LRN | -0.161% | 75.2% | 2044 |
| FRAN@2011-07-22 | FRAN | -0.156% | 73.0% | 1098 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-05 | PBYI@2012-10-19 | PBYI | -0.02761 | 37.7% | -1.0398% | 48.8% |  |
| 2016-01-20 | SYNA@2004-01-02 | SYNA | -0.03870 | 26.6% | -1.0290% | 48.3% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.01244 | 81.4% | -1.0121% | 47.5% |  |
| 2018-11-12 | LITE@2015-08-04 | LITE | -0.02966 | -33.0% | 0.9779% | -45.9% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | -0.01934 | 47.3% | -0.9145% | 42.9% |  |
| 2018-02-06 | LITE@2015-08-04 | LITE | -0.04238 | 21.2% | -0.9003% | 42.2% |  |
| 2020-02-04 | PBYI@2012-10-19 | PBYI | -0.02739 | 31.6% | -0.8654% | 40.6% |  |
| 2016-01-27 | LCI@2004-01-02 | LCI | -0.03897 | -21.1% | 0.8232% | -38.6% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.01365 | 59.3% | -0.8095% | 38.0% |  |
| 2014-02-06 | AKAM@2004-01-02 | AKAM | -0.03741 | 20.6% | -0.7699% | 36.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.26 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **50,710**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
