# r2_pm1_resid_mom_beta__rank

Main, ranked instead of z-scored.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.16 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -62% / 12% / 17% |
| rank IC (1 session ahead), mean | 0.0089 |
| IC information ratio, annualised | 1.39 |
| IC t-stat (Newey-West, 10 lags) | 4.60 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0089 / 4.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 0.73% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.13 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.41 | 0.13 |
| residual Sharpe after momentum and reversal | 0.16 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.14 |
| rank IC x 100 | 0.89 | 1.01 |
| IC t-stat | 4.60 | 3.95 |
| P&L t-stat, gross, unsmoothed | 1.35 | 0.41 |
| Sharpe, gross, best-net half-life | 0.41 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.89 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.16** | 0.84 | 0.00 | 0.90 |
| unsmoothed (h0) | 0.41 | 0.23 | 0.90 | -0.00 | 0.98 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.13 | 0.17 | -0.00 | -0.03 | 0.02 | 0.91 | -0.01 | 0.48 | 0.11 | -0.30 | -0.39 | -0.30 | -0.20 | 0.34 | 0.89 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.41 | 0.27% | 1.17% | 9.3% |
| 2 | 0.21 | 0.41 | 0.86% | 0.58% | 4.6% |
| 5 | 0.24 | 0.40 | 0.98% | 0.44% | 3.5% |
| 10 | 0.24 | 0.39 | 1.00% | 0.37% | 2.9% |
| 20 | 0.24 | 0.38 | 0.97% | 0.33% | 2.6% |
| 40 | 0.25 | 0.39 | 1.01% | 0.30% | 2.4% |
| 60 | 0.28 | 0.41 | 1.11% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.89 | 0.88 | 0.88 | 0.88 | 0.88 | 0.88 | 0.87 | 0.88 | 0.86 | 0.85 | 0.86 | 0.85 | 0.83 | 0.82 | 0.82 | 0.83 | 0.82 | 0.82 | 0.81 | 0.79 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.71 | 0.56 | 0.37 | 0.43 | -0.04 | 0.56 | 0.37 |
| 2013 | 0.60 | 0.82 | 0.61 | 0.76 | 0.22 | 0.82 | 0.61 |
| 2014 | 0.67 | 0.43 | 0.21 | 0.57 | 0.04 | 0.43 | 0.21 |
| 2015 | 2.26 | 1.52 | 1.41 | 1.47 | 1.20 | 1.52 | 1.41 |
| 2016 | -0.08 | -1.41 | -1.55 | -1.13 | -1.54 | -1.41 | -1.55 |
| 2017 | 1.08 | 0.68 | 0.51 | 0.81 | 0.38 | 0.68 | 0.51 |
| 2018 | 1.16 | 0.56 | 0.40 | 0.93 | 0.55 | 0.56 | 0.40 |
| 2019 | 0.17 | -0.37 | -0.49 | -0.52 | -0.85 | -0.37 | -0.49 |
| 2020 | 1.17 | 0.67 | 0.57 | 0.15 | -0.06 | 0.67 | 0.57 |
| 2021 | 1.20 | 0.83 | 0.70 | 1.03 | 0.66 | 0.83 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -62% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.66% against 1.66%).
- Against the market: long side 0.93% a year (Sharpe 0.42), short side 0.73% (Sharpe 0.38; positive = its names lagged the market); long share 56%. Raw: long 8.77%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.20% | 0.16 | 0.32 |
| mid | 61% | 1.00% | 0.58 | 0.34 |
| high | 27% | 0.46% | 0.26 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.040% | 2.4% | 989 |
| AXSM@2015-11-19 | AXSM | 0.040% | 2.4% | 695 |
| AMC@2013-12-18 | AMC | -0.036% | -2.2% | 1491 |
| FLGT@2016-09-29 | FLGT | 0.035% | 2.1% | 442 |
| WLT@2004-01-02 | WLT | 0.035% | 2.1% | 670 |
| EHTH@2006-10-13 | EHTH | 0.033% | 2.0% | 1802 |
| SHOP@2015-05-21 | SHOP | 0.033% | 2.0% | 1407 |
| SDRL@2010-04-15 | SDRL | 0.033% | 2.0% | 1151 |
| INHX@2004-06-04 |  | 0.032% | 1.9% | 40 |
| BCEI@2011-12-15 |  | 0.032% | 1.9% | 1590 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00218 | 140.1% | 0.3056% | 1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00093 | 199.7% | 0.1856% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00127 | 145.0% | 0.1846% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00065 | 230.9% | -0.1500% | -0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00167 | 85.8% | -0.1430% | -0.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00197 | 70.5% | 0.1387% | 0.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00154 | 87.3% | 0.1348% | 0.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00165 | -81.2% | -0.1342% | -0.8% | yes |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00128 | 101.1% | 0.1298% | 0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00132 | 95.2% | -0.1258% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: -64% of the gross P&L (12% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.66% against 1.69%).
- Against the market: long side 1.02% a year (Sharpe 0.46), short side 0.67% (Sharpe 0.33; positive = its names lagged the market); long share 60%. Raw: long 8.86%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.07% | 0.05 | 0.32 |
| mid | 65% | 1.10% | 0.64 | 0.34 |
| high | 31% | 0.53% | 0.30 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.033% | 2.0% | 695 |
| ENPH@2012-03-30 | ENPH | 0.032% | 1.9% | 989 |
| LL@2007-11-09 | LL | 0.032% | 1.9% | 2075 |
| TGTX@2013-05-30 | TGTX | 0.032% | 1.9% | 1558 |
| ARIA@2004-01-02 |  | 0.032% | 1.9% | 1257 |
| SHOP@2015-05-21 | SHOP | 0.029% | 1.7% | 1407 |
| FLGT@2016-09-29 | FLGT | 0.029% | 1.7% | 442 |
| CCw@2015-06-19 | CC | 0.028% | 1.7% | 1385 |
| STNE@2018-10-25 | STNE | 0.028% | 1.6% | 545 |
| TCK@2006-06-29 | TECK | 0.028% | 1.6% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00175 | 140.1% | 0.2451% | 1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00083 | 199.7% | 0.1650% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00105 | 145.0% | 0.1525% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 230.9% | -0.1523% | -0.9% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00076 | 188.8% | -0.1439% | -0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00044 | 295.4% | -0.1311% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00094 | 130.0% | -0.1223% | -0.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00142 | -81.2% | -0.1150% | -0.7% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00066 | 171.6% | -0.1134% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00058 | 193.5% | -0.1129% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.96 | 1.13 |

## Trials

Trials in this window, every evaluation counted: **1,626**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
