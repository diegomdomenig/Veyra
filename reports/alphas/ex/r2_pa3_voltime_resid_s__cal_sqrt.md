# r2_pa3_voltime_resid_s__cal_sqrt

__cal (EWMA half-life 10 of the daily PCA residual over sd) with each day's residual x (Vbar / dv)^0.5.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.21** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.89 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.26 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.41 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.40 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.93% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.89% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.21 | 1.19 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 1.02 | 0.91 |
| residual Sharpe after momentum and reversal | 0.89 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 1.23 |
| rank IC x 100 | 0.04 | 0.04 |
| IC t-stat | 0.41 | 0.37 |
| P&L t-stat, gross, unsmoothed | 2.40 | 2.30 |
| Sharpe, gross, best-net half-life | 1.12 | 1.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.67 |
| best-net half-life | 40 | 40 |
| style R² | 0.26 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.21 | **0.89** | 0.08 | 0.24 | 0.31 |
| unsmoothed (h0) | 1.02 | 0.60 | 0.10 | 0.46 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.20 | 0.15 | -0.08 | 0.02 | 0.20 | 0.28 | -0.37 | 0.12 | -0.10 | -0.05 | 0.01 | -0.04 | -0.06 | 0.13 | 0.26 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | 1.02 | -2.32% | 4.39% | 34.9% |
| 2 | 0.02 | 1.11 | 0.04% | 1.96% | 15.5% |
| 5 | 0.34 | 1.20 | 0.62% | 1.34% | 10.6% |
| 10 | 0.46 | 1.21 | 0.81% | 1.04% | 8.3% |
| 20 | 0.54 | 1.18 | 0.91% | 0.84% | 6.7% |
| 40 | 0.56 | 1.12 | 0.93% | 0.70% | 5.5% |
| 60 | 0.52 | 1.04 | 0.87% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.07 | 0.10 | 0.08 | 0.09 | 0.12 | 0.11 | 0.12 | 0.11 | 0.15 | 0.17 | 0.14 | 0.15 | 0.10 | 0.11 | 0.09 | 0.06 | 0.02 | 0.01 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 1.53 | 0.39 | 1.18 | -2.99 | 2.54 | 1.72 |
| 2013 | 0.15 | 1.22 | -0.06 | 1.17 | -3.42 | 1.21 | 0.34 |
| 2014 | 0.10 | 0.41 | -0.47 | 0.58 | -2.54 | 0.16 | -0.47 |
| 2015 | 0.10 | -0.48 | -1.53 | 1.27 | -2.43 | -1.43 | -2.10 |
| 2016 | -0.39 | 0.54 | -0.38 | -0.87 | -4.12 | 0.33 | -0.33 |
| 2017 | 0.30 | 2.22 | 1.20 | 1.79 | -2.23 | 2.38 | 1.74 |
| 2018 | 0.21 | 0.43 | -0.50 | 2.44 | -0.93 | -0.38 | -1.04 |
| 2019 | -0.45 | 1.68 | 0.61 | -0.55 | -4.13 | 2.62 | 1.89 |
| 2020 | 0.34 | 1.97 | 1.59 | 1.80 | 0.96 | 1.67 | 1.33 |
| 2021 | 0.13 | 2.34 | 1.69 | 1.85 | -0.09 | 2.22 | 1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.21

- Top 1% of name-days: 69% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 2.13% against 2.10%).
- Against the market: long side 1.02% a year (Sharpe 1.05), short side 1.10% (Sharpe 1.20; positive = its names lagged the market); long share 48%. Raw: long 8.85%, short -6.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.79% | 0.98 | 0.33 |
| mid | 36% | 0.75% | 0.83 | 0.33 |
| high | 27% | 0.56% | 0.66 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.036% | 1.7% | 868 |
| INSM@2004-01-02 | INSM | 0.032% | 1.5% | 2016 |
| MRNA@2018-12-07 | MRNA | 0.030% | 1.4% | 486 |
| TGI@2004-01-02 | TGI | 0.030% | 1.4% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.025% | -1.2% | 1933 |
| OCN@2004-01-02 | OCN | 0.025% | 1.2% | 1086 |
| SMTC@2004-01-02 | SMTC | 0.025% | 1.2% | 2517 |
| W@2014-10-02 | W | -0.025% | -1.2% | 1535 |
| TRUP@2014-07-18 | TRUP | -0.023% | -1.1% | 907 |
| INSY@2013-05-02 | INSY | -0.023% | -1.1% | 1137 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00107 | 295.4% | -0.3175% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00085 | 230.9% | -0.1966% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00107 | 171.6% | 0.1829% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00079 | 193.5% | -0.1528% | -0.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00066 | 229.0% | -0.1506% | -0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00113 | 130.0% | -0.1469% | -0.7% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00182 | 62.5% | 0.1138% | 0.5% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00149 | 74.6% | -0.1112% | -0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00076 | 146.0% | 0.1104% | 0.5% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00137 | 78.6% | -0.1080% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.02

- Top 1% of name-days: 75% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.35% against 2.32%).
- Against the market: long side 1.17% a year (Sharpe 0.94), short side 1.16% (Sharpe 1.02; positive = its names lagged the market); long share 50%. Raw: long 9.02%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.69% | 0.75 | 0.33 |
| mid | 38% | 0.88% | 0.81 | 0.33 |
| high | 33% | 0.76% | 0.78 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.040% | 1.7% | 2011 |
| W@2014-10-02 | W | -0.027% | -1.2% | 1535 |
| TLRY@2018-07-19 | TLRY | 0.027% | 1.2% | 549 |
| TK@2004-01-02 | TK | -0.026% | -1.1% | 1742 |
| VECO@2004-01-02 | VECO | 0.025% | 1.1% | 2517 |
| BZH@2004-01-02 | BZH | 0.024% | 1.0% | 2268 |
| SMTC@2004-01-02 | SMTC | 0.024% | 1.0% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.023% | -1.0% | 901 |
| VSTO@2015-02-10 | VSTO | -0.023% | -1.0% | 1452 |
| NVAX@2004-01-02 | NVAX | 0.023% | 1.0% | 868 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00064 | 295.4% | -0.1881% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00105 | 130.0% | -0.1360% | -0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00092 | 146.0% | 0.1345% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00058 | 230.9% | -0.1342% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00077 | 170.8% | 0.1321% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00095 | 130.4% | 0.1234% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00098 | 119.6% | 0.1172% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00112 | 95.1% | -0.1063% | -0.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00093 | 108.3% | -0.1009% | -0.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00106 | -92.8% | 0.0979% | 0.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.01 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **3,264**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
