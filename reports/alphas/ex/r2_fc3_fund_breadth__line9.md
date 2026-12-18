# r2_fc3_fund_breadth__line9

Diagnostic: signal 9 alone as a magnitude (G4(revenue) - G4(inventory)), state from t_Q.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.26 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.45 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -51% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 1.75 |
| IC t-stat (Newey-West, 10 lags) | 5.04 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 5.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.32 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.36 |
| residual Sharpe after momentum and reversal | 0.26 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.35 |
| rank IC x 100 | 0.49 | 0.52 |
| IC t-stat | 5.04 | 4.96 |
| P&L t-stat, gross, unsmoothed | 1.32 | 1.05 |
| Sharpe, gross, best-net half-life | 0.45 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.34 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.26** | 0.25 | 0.02 | 0.31 |
| unsmoothed (h0) | 0.45 | 0.26 | 0.25 | 0.02 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.14 | 0.02 | -0.03 | 0.01 | -0.03 | 0.49 | -0.05 | 0.06 | 0.19 | -0.20 | -0.19 | -0.07 | -0.09 | 0.27 | 0.34 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.45 | 0.15% | 0.51% | 4.0% |
| 2 | 0.05 | 0.38 | 0.10% | 0.42% | 3.4% |
| 5 | 0.04 | 0.35 | 0.08% | 0.39% | 3.1% |
| 10 | 0.02 | 0.31 | 0.03% | 0.37% | 2.9% |
| 20 | 0.01 | 0.30 | 0.03% | 0.35% | 2.8% |
| 40 | 0.03 | 0.31 | 0.06% | 0.32% | 2.6% |
| 60 | 0.06 | 0.34 | 0.11% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.47 | 0.44 | 0.44 | 0.43 | 0.43 | 0.43 | 0.44 | 0.43 | 0.42 | 0.42 | 0.43 | 0.44 | 0.42 | 0.41 | 0.41 | 0.41 | 0.41 | 0.41 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.68 | 1.37 | 0.82 | 1.37 | 0.82 | 1.37 | 0.82 |
| 2013 | 0.27 | 0.32 | -0.24 | 0.32 | -0.24 | 0.32 | -0.24 |
| 2014 | 0.60 | 1.36 | 0.86 | 1.36 | 0.86 | 1.36 | 0.86 |
| 2015 | 1.27 | 2.40 | 1.99 | 2.40 | 1.99 | 2.40 | 1.99 |
| 2016 | 0.15 | -1.57 | -1.98 | -1.57 | -1.98 | -1.57 | -1.98 |
| 2017 | 1.02 | 2.23 | 1.75 | 2.23 | 1.75 | 2.23 | 1.75 |
| 2018 | 0.28 | 0.20 | -0.24 | 0.20 | -0.24 | 0.20 | -0.24 |
| 2019 | 0.11 | 0.07 | -0.28 | 0.07 | -0.28 | 0.07 | -0.28 |
| 2020 | -0.20 | -1.29 | -1.53 | -1.29 | -1.53 | -1.29 | -1.53 |
| 2021 | 0.72 | 1.93 | 1.57 | 1.93 | 1.57 | 1.93 | 1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: -51% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.88% against 0.91%).
- Against the market: long side 0.55% a year (Sharpe 0.33), short side 0.34% (Sharpe 0.23; positive = its names lagged the market); long share 62%. Raw: long 8.42%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.24% | -0.22 | 0.33 |
| mid | 98% | 0.89% | 0.82 | 0.32 |
| high | 29% | 0.27% | 0.26 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.064% | -7.1% | 2285 |
| SPWRA@2008-09-30 | SPWR | 0.062% | 6.9% | 2331 |
| GKOS@2015-06-25 | GKOS | -0.061% | -6.8% | 1342 |
| NVCR@2015-10-02 | NVCR | 0.061% | 6.7% | 1113 |
| TLRY@2018-07-19 | TLRY | 0.054% | 5.9% | 519 |
| REGI@2012-01-19 | REGI | 0.054% | 5.9% | 1677 |
| BBBY@2004-01-02 | BBBY | -0.052% | -5.7% | 2496 |
| TSLA@2010-06-29 | TSLA | 0.051% | 5.6% | 2420 |
| MELI@2007-08-10 | MELI | -0.049% | -5.4% | 1296 |
| WTW@2004-01-02 | WW | -0.048% | -5.3% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00230 | 172.2% | 0.3958% | 4.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00177 | 170.8% | 0.3024% | 3.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00224 | 130.0% | 0.2914% | 3.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00199 | 146.0% | 0.2912% | 3.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00250 | 97.6% | 0.2445% | 2.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00237 | -92.8% | 0.2202% | 2.4% | yes |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00205 | 92.5% | 0.1893% | 2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00121 | 134.8% | -0.1636% | -1.8% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00196 | -82.8% | -0.1621% | -1.8% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00153 | 103.9% | -0.1590% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.64 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **21,842**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
