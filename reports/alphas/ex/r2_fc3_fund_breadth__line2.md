# r2_fc3_fund_breadth__line2

Diagnostic: signal 2 alone as a magnitude (gross margin change), state from t_Q.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.12 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -211% / 12% / 15% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 1.82 |
| IC t-stat (Newey-West, 10 lags) | 5.72 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 5.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.02 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / -0.58% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 55% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.31 | 0.24 |
| residual Sharpe after momentum and reversal | 0.12 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.35 |
| rank IC x 100 | 0.49 | 0.53 |
| IC t-stat | 5.72 | 5.65 |
| P&L t-stat, gross, unsmoothed | 1.02 | 0.78 |
| Sharpe, gross, best-net half-life | 0.31 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.11 |
| best-net half-life | 0 | 0 |
| style R² | 0.42 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.31 | **0.12** | 0.27 | -0.02 | 0.43 |
| unsmoothed (h0) | 0.31 | 0.12 | 0.27 | -0.02 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.12 | 0.03 | 0.04 | -0.03 | -0.05 | 0.60 | 0.02 | 0.21 | 0.19 | -0.22 | -0.20 | -0.12 | -0.09 | 0.19 | 0.42 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.31 | -0.17% | 0.50% | 4.0% |
| 2 | -0.12 | 0.25 | -0.22% | 0.42% | 3.4% |
| 5 | -0.16 | 0.19 | -0.30% | 0.40% | 3.2% |
| 10 | -0.19 | 0.14 | -0.37% | 0.38% | 3.0% |
| 20 | -0.20 | 0.12 | -0.38% | 0.36% | 2.8% |
| 40 | -0.23 | 0.08 | -0.43% | 0.33% | 2.6% |
| 60 | -0.22 | 0.08 | -0.42% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.47 | 0.47 | 0.46 | 0.45 | 0.46 | 0.44 | 0.45 | 0.43 | 0.43 | 0.43 | 0.41 | 0.41 | 0.41 | 0.39 | 0.38 | 0.38 | 0.38 | 0.38 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 0.24 | -0.21 | 0.24 | -0.21 | 0.24 | -0.21 |
| 2013 | 0.39 | 0.05 | -0.54 | 0.05 | -0.54 | 0.05 | -0.54 |
| 2014 | 0.43 | 1.52 | 1.00 | 1.52 | 1.00 | 1.52 | 1.00 |
| 2015 | 0.61 | 0.16 | -0.27 | 0.16 | -0.27 | 0.16 | -0.27 |
| 2016 | 0.27 | -0.86 | -1.24 | -0.86 | -1.24 | -0.86 | -1.24 |
| 2017 | 1.13 | 1.95 | 1.53 | 1.95 | 1.53 | 1.95 | 1.53 |
| 2018 | 0.59 | 0.62 | 0.12 | 0.62 | 0.12 | 0.62 | 0.12 |
| 2019 | 0.05 | -0.85 | -1.27 | -0.85 | -1.27 | -0.85 | -1.27 |
| 2020 | 0.49 | 0.08 | -0.21 | 0.08 | -0.21 | 0.08 | -0.21 |
| 2021 | 0.60 | 0.81 | 0.43 | 0.81 | 0.43 | 0.81 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.31

- Top 1% of name-days: -211% of the gross P&L (12% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.79% against 0.58%).
- Against the market: long side 1.14% a year (Sharpe 0.62), short side -0.58% (Sharpe -0.39; positive = its names lagged the market); long share 204%. Raw: long 9.02%, short -8.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.03% | -0.03 | 0.35 |
| mid | 124% | 0.72% | 0.72 | 0.33 |
| high | -18% | -0.11% | -0.12 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.101% | -17.5% | 2285 |
| ENPH@2012-03-30 | ENPH | 0.069% | 11.9% | 989 |
| EXAS@2004-01-02 | EXAS | 0.065% | 11.3% | 1953 |
| BE@2018-07-25 | BE | 0.058% | 10.1% | 499 |
| SOLR@2008-07-24 |  | 0.054% | 9.3% | 506 |
| WFR@2004-01-02 | SUNE | -0.053% | -9.2% | 619 |
| SLCA@2012-02-01 | SLCA | -0.049% | -8.4% | 1316 |
| RH@2012-11-02 | RH | 0.046% | 8.0% | 2055 |
| MELI@2007-08-10 | MELI | -0.044% | -7.6% | 2517 |
| NVCR@2015-10-02 | NVCR | 0.043% | 7.4% | 1113 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00214 | 134.8% | -0.2883% | -5.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00184 | 130.0% | -0.2387% | -4.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00135 | 170.8% | 0.2304% | 4.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00210 | 103.9% | -0.2179% | -3.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00231 | -92.8% | 0.2141% | 3.7% | yes |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00216 | 92.7% | -0.2007% | -3.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00151 | 120.1% | -0.1814% | -3.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00196 | 91.1% | 0.1790% | 3.1% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00201 | -82.8% | -0.1661% | -2.9% | yes |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00211 | 75.0% | -0.1581% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.67 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **21,520**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
