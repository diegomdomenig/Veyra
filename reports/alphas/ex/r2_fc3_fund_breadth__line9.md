# r2_fc3_fund_breadth__line9

Diagnostic: signal 9 alone as a magnitude (G4(revenue) - G4(inventory)), state from t_Q.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.27 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -47% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.79 |
| IC t-stat (Newey-West, 10 lags) | 5.14 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 5.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.35% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.37 |
| residual Sharpe after momentum and reversal | 0.27 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.36 |
| rank IC x 100 | 0.50 | 0.53 |
| IC t-stat | 5.14 | 5.08 |
| P&L t-stat, gross, unsmoothed | 1.35 | 1.08 |
| Sharpe, gross, best-net half-life | 0.46 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.05 |
| best-net half-life | 0 | 0 |
| style R² | 0.34 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.27** | 0.25 | 0.02 | 0.32 |
| unsmoothed (h0) | 0.46 | 0.27 | 0.25 | 0.02 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.14 | 0.03 | -0.03 | 0.01 | -0.03 | 0.49 | -0.05 | 0.06 | 0.19 | -0.20 | -0.19 | -0.07 | -0.09 | 0.27 | 0.34 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.46 | 0.17% | 0.50% | 4.0% |
| 2 | 0.06 | 0.39 | 0.12% | 0.42% | 3.4% |
| 5 | 0.04 | 0.35 | 0.09% | 0.39% | 3.1% |
| 10 | 0.02 | 0.31 | 0.03% | 0.37% | 2.9% |
| 20 | 0.02 | 0.31 | 0.03% | 0.35% | 2.8% |
| 40 | 0.04 | 0.32 | 0.09% | 0.32% | 2.6% |
| 60 | 0.07 | 0.35 | 0.13% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.48 | 0.45 | 0.45 | 0.44 | 0.43 | 0.44 | 0.45 | 0.44 | 0.43 | 0.43 | 0.43 | 0.44 | 0.43 | 0.42 | 0.41 | 0.42 | 0.42 | 0.42 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 1.37 | 0.82 | 1.37 | 0.82 | 1.37 | 0.82 |
| 2013 | 0.28 | 0.19 | -0.38 | 0.19 | -0.38 | 0.19 | -0.38 |
| 2014 | 0.60 | 1.32 | 0.82 | 1.32 | 0.82 | 1.32 | 0.82 |
| 2015 | 1.27 | 2.41 | 2.00 | 2.41 | 2.00 | 2.41 | 2.00 |
| 2016 | 0.15 | -1.59 | -2.00 | -1.59 | -2.00 | -1.59 | -2.00 |
| 2017 | 1.05 | 2.31 | 1.82 | 2.31 | 1.82 | 2.31 | 1.82 |
| 2018 | 0.31 | 0.24 | -0.20 | 0.24 | -0.20 | 0.24 | -0.20 |
| 2019 | 0.10 | 0.04 | -0.31 | 0.04 | -0.31 | 0.04 | -0.31 |
| 2020 | -0.17 | -1.22 | -1.47 | -1.22 | -1.47 | -1.22 | -1.47 |
| 2021 | 0.74 | 2.00 | 1.64 | 2.00 | 1.64 | 2.00 | 1.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: -47% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.89% against 0.93%).
- Against the market: long side 0.56% a year (Sharpe 0.33), short side 0.35% (Sharpe 0.23; positive = its names lagged the market); long share 62%. Raw: long 8.44%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | -0.24% | -0.22 | 0.33 |
| mid | 95% | 0.88% | 0.81 | 0.32 |
| high | 32% | 0.29% | 0.29 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.064% | -6.9% | 2285 |
| SPWRA@2008-09-30 | SPWR | 0.063% | 6.7% | 2331 |
| GKOS@2015-06-25 | GKOS | -0.061% | -6.6% | 1342 |
| NVCR@2015-10-02 | NVCR | 0.061% | 6.6% | 1113 |
| TLRY@2018-07-19 | TLRY | 0.055% | 6.0% | 521 |
| REGI@2012-01-19 | REGI | 0.053% | 5.8% | 1677 |
| BBBY@2004-01-02 | BBBY | -0.052% | -5.6% | 2496 |
| TSLA@2010-06-29 | TSLA | 0.050% | 5.4% | 2420 |
| MELI@2007-08-10 | MELI | -0.049% | -5.3% | 1296 |
| WTW@2004-01-02 | WW | -0.049% | -5.2% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00229 | 172.2% | 0.3948% | 4.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00177 | 170.8% | 0.3022% | 3.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00225 | 130.0% | 0.2927% | 3.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00200 | 146.0% | 0.2919% | 3.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00248 | 97.6% | 0.2420% | 2.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00238 | -92.8% | 0.2204% | 2.4% | yes |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00204 | 92.5% | 0.1886% | 2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00122 | 134.8% | -0.1642% | -1.8% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00195 | -82.8% | -0.1614% | -1.7% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00154 | 103.9% | -0.1604% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.65 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **59,306**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
