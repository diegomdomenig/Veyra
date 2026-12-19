# r2_pa32_fresh_divergence__ctrl_pa23

Control (PA23 distance_pairs, the unweighted spread): minus the mean over the same 5 pairs of clip(z, -4, 4), every gap at full weight.

Family PX-A, catalogue idea PA32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 202% / 11% / -16% |
| rank IC (1 session ahead), mean | -0.0039 |
| IC information ratio, annualised | -0.80 |
| IC t-stat (Newey-West, 10 lags) | -2.30 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0039 / -2.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.74 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 5.8% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / -0.28% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.28 |
| residual Sharpe after momentum and reversal | 0.43 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.29 |
| rank IC x 100 | -0.39 | -0.42 |
| IC t-stat | -2.30 | -2.14 |
| P&L t-stat, gross, unsmoothed | 0.74 | 0.83 |
| Sharpe, gross, best-net half-life | 0.06 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.05 |
| best-net half-life | 5 | 5 |
| style R² | 0.79 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.43** | -0.56 | 0.38 | 0.77 |
| unsmoothed (h0) | 0.26 | 0.43 | -0.56 | 0.38 | 0.77 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.30 | -0.10 | -0.08 | 0.07 | 0.15 | -0.77 | -0.24 | -0.25 | -0.32 | 0.32 | 0.37 | 0.28 | 0.28 | -0.21 | 0.79 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.26 | -1.53% | 2.12% | 16.9% |
| 2 | -0.22 | 0.16 | -0.75% | 1.03% | 8.2% |
| 5 | -0.22 | 0.06 | -0.76% | 0.73% | 5.8% |
| 10 | -0.27 | -0.04 | -0.95% | 0.57% | 4.5% |
| 20 | -0.33 | -0.14 | -1.25% | 0.46% | 3.6% |
| 40 | -0.39 | -0.23 | -1.56% | 0.38% | 3.0% |
| 60 | -0.42 | -0.27 | -1.73% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.39 | -0.40 | -0.42 | -0.45 | -0.45 | -0.45 | -0.45 | -0.46 | -0.46 | -0.45 | -0.44 | -0.46 | -0.47 | -0.49 | -0.49 | -0.49 | -0.52 | -0.52 | -0.54 | -0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 1.33 | 0.38 | 1.33 | 0.38 | 1.16 | 0.79 |
| 2013 | -0.34 | -0.37 | -1.63 | -0.37 | -1.63 | -0.32 | -0.80 |
| 2014 | -0.31 | -0.40 | -1.54 | -0.40 | -1.54 | -0.11 | -0.54 |
| 2015 | -1.43 | -1.70 | -2.51 | -1.70 | -2.51 | -1.72 | -2.03 |
| 2016 | 0.24 | 1.60 | 0.58 | 1.60 | 0.58 | 1.86 | 1.47 |
| 2017 | -0.51 | -0.44 | -1.42 | -0.44 | -1.42 | -0.60 | -0.98 |
| 2018 | -0.81 | -0.35 | -1.31 | -0.35 | -1.31 | -0.71 | -1.07 |
| 2019 | 0.15 | 0.81 | 0.01 | 0.81 | 0.01 | 0.74 | 0.43 |
| 2020 | -0.44 | 0.97 | 0.57 | 0.97 | 0.57 | 0.38 | 0.22 |
| 2021 | -0.59 | 0.19 | -0.54 | 0.19 | -0.54 | -0.27 | -0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: 202% of the gross P&L (11% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.91% against 0.85%).
- Against the market: long side 0.73% a year (Sharpe 0.43), short side 0.12% (Sharpe 0.07; positive = its names lagged the market); long share 86%. Raw: long 8.61%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 0.71% | 0.59 | 0.33 |
| mid | -10% | -0.08% | -0.07 | 0.33 |
| high | 26% | 0.22% | 0.15 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.048% | -5.6% | 2273 |
| INSM@2004-01-02 | INSM | 0.034% | 4.0% | 1999 |
| LNG@2004-01-02 | LNG | -0.032% | -3.8% | 2478 |
| RH@2012-11-02 | RH | -0.030% | -3.6% | 2034 |
| ENPH@2012-03-30 | ENPH | -0.029% | -3.4% | 945 |
| TSLA@2010-06-29 | TSLA | -0.029% | -3.4% | 2498 |
| CHGG@2013-11-13 | CHGG | -0.028% | -3.3% | 1083 |
| GPAC@2015-10-29 | PRPL | -0.028% | -3.3% | 424 |
| IFSIA@2004-01-02 | TILE | 0.027% | 3.2% | 2502 |
| MGNX@2013-10-10 | MGNX | 0.027% | 3.2% | 1485 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00109 | 170.8% | 0.1867% | 2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00082 | 193.5% | -0.1591% | -1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00087 | 171.6% | 0.1499% | 1.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00116 | 119.6% | 0.1389% | 1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00144 | 95.2% | -0.1369% | -1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00100 | 130.0% | 0.1298% | 1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00046 | 281.1% | -0.1282% | -1.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00143 | -81.2% | 0.1159% | 1.4% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 130.4% | 0.1103% | 1.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00095 | -92.8% | -0.0877% | -1.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.48 | -0.45 |

## Trials

Trials in this window, every evaluation counted: **73,453**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
