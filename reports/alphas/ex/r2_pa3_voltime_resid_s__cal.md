# r2_pa3_voltime_resid_s__cal

Control for __vclock: the same memory on a calendar clock (half-life 10 sessions).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.30** |
| Sharpe, gross, unsmoothed | 1.15 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.06 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.37 / 1.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.34 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.65 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 1.08% |
| daily turnover | 7.2% |
| cost-model cost a year | 2.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / 1.15% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.30 | 1.25 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 1.15 | 1.00 |
| residual Sharpe after momentum and reversal | 1.06 | 1.14 |
| Sharpe, gross, returns clipped at ±30% | 1.37 | 1.31 |
| rank IC x 100 | 0.14 | 0.14 |
| IC t-stat | 1.34 | 1.38 |
| P&L t-stat, gross, unsmoothed | 2.65 | 2.51 |
| Sharpe, gross, best-net half-life | 1.25 | 1.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 | 0.70 |
| best-net half-life | 20 | 20 |
| style R² | 0.29 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.30 | **1.06** | -0.00 | 0.26 | 0.28 |
| unsmoothed (h0) | 1.15 | 0.85 | 0.05 | 0.49 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.30 | 0.06 | -0.09 | 0.03 | 0.21 | -0.04 | -0.44 | 0.04 | -0.19 | 0.07 | 0.15 | 0.10 | 0.01 | 0.03 | 0.29 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 1.15 | -1.82% | 4.28% | 33.9% |
| 2 | 0.16 | 1.22 | 0.34% | 1.96% | 15.6% |
| 5 | 0.44 | 1.29 | 0.83% | 1.38% | 10.9% |
| 10 | 0.55 | 1.30 | 0.99% | 1.10% | 8.7% |
| 20 | 0.60 | 1.25 | 1.08% | 0.91% | 7.2% |
| 40 | 0.57 | 1.14 | 1.04% | 0.77% | 6.1% |
| 60 | 0.51 | 1.03 | 0.95% | 0.71% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.15 | 0.17 | 0.13 | 0.13 | 0.16 | 0.15 | 0.16 | 0.15 | 0.17 | 0.18 | 0.14 | 0.16 | 0.10 | 0.11 | 0.09 | 0.06 | 0.03 | 0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 2.16 | 1.11 | 2.43 | -1.51 | 2.44 | 1.60 |
| 2013 | 0.14 | 0.36 | -0.96 | 0.49 | -3.98 | 0.32 | -0.78 |
| 2014 | 0.12 | 0.19 | -0.70 | 0.30 | -2.60 | 0.03 | -0.70 |
| 2015 | 0.06 | -0.53 | -1.54 | 1.20 | -2.06 | -1.09 | -1.91 |
| 2016 | -0.11 | 1.28 | 0.38 | -0.10 | -3.13 | 1.60 | 0.82 |
| 2017 | 0.32 | 2.13 | 1.03 | 1.53 | -2.40 | 2.32 | 1.41 |
| 2018 | 0.22 | 0.52 | -0.48 | 2.56 | -0.71 | -0.05 | -0.88 |
| 2019 | -0.28 | 2.07 | 1.02 | -0.26 | -3.64 | 2.69 | 1.83 |
| 2020 | 0.47 | 2.16 | 1.78 | 2.09 | 1.27 | 2.02 | 1.67 |
| 2021 | 0.18 | 2.21 | 1.57 | 1.76 | 0.01 | 1.97 | 1.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.30

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.37 (return a year 2.39% against 2.34%).
- Against the market: long side 1.10% a year (Sharpe 1.11), short side 1.25% (Sharpe 1.33; positive = its names lagged the market); long share 47%. Raw: long 8.93%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.82% | 0.98 | 0.33 |
| mid | 38% | 0.88% | 0.98 | 0.33 |
| high | 27% | 0.64% | 0.69 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.033% | 1.4% | 2517 |
| INSM@2004-01-02 | INSM | 0.033% | 1.4% | 2016 |
| IDIX@2004-07-22 | IDIX | -0.033% | -1.4% | 190 |
| NVAX@2004-01-02 | NVAX | 0.027% | 1.1% | 868 |
| CLVS@2011-11-16 | CLVS | -0.025% | -1.1% | 1796 |
| PTLA@2013-05-22 | PTLA | -0.024% | -1.0% | 1377 |
| WWE@2004-01-02 | WWE | -0.024% | -1.0% | 2517 |
| OCN@2004-01-02 | OCN | 0.023% | 1.0% | 1086 |
| TRUP@2014-07-18 | TRUP | -0.023% | -1.0% | 907 |
| W@2014-10-02 | W | -0.023% | -1.0% | 1535 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00112 | 229.0% | -0.2576% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00102 | 193.5% | -0.1976% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00083 | 230.9% | -0.1926% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00107 | 171.6% | 0.1836% | 0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00061 | 295.4% | -0.1793% | -0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1213% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00098 | 119.6% | 0.1172% | 0.5% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00184 | 62.5% | 0.1151% | 0.5% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00184 | 59.9% | 0.1102% | 0.5% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00133 | 74.6% | -0.0996% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.15

- Top 1% of name-days: 68% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 2.75% against 2.71%).
- Against the market: long side 1.41% a year (Sharpe 1.12), short side 1.30% (Sharpe 1.09; positive = its names lagged the market); long share 52%. Raw: long 9.26%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.89% | 0.96 | 0.33 |
| mid | 37% | 1.00% | 0.91 | 0.33 |
| high | 30% | 0.82% | 0.79 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.042% | 1.5% | 2011 |
| VECO@2004-01-02 | VECO | 0.031% | 1.1% | 2517 |
| W@2014-10-02 | W | -0.030% | -1.1% | 1535 |
| ITCI@2014-01-31 | ITCI | -0.026% | -1.0% | 1556 |
| SPWRA@2008-09-30 | SPWR | 0.026% | 1.0% | 2253 |
| TK@2004-01-02 | TK | -0.026% | -0.9% | 1742 |
| GLNG@2004-01-02 | GLNG | 0.026% | 0.9% | 2517 |
| DSW@2005-06-29 | DBI | 0.025% | 0.9% | 2075 |
| HA@2004-01-02 | HA | -0.024% | -0.9% | 2331 |
| TEX@2004-01-02 | TEX | 0.024% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00068 | 229.0% | -0.1564% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00079 | 193.5% | -0.1537% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00090 | 170.8% | 0.1535% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00063 | 230.9% | -0.1444% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00107 | 119.6% | 0.1282% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00089 | 130.0% | -0.1154% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00086 | 130.4% | 0.1128% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00109 | 95.1% | -0.1033% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00068 | 145.0% | 0.0984% | 0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00066 | 146.0% | 0.0970% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.05 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **2,914**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
