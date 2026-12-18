# r2_pa3_voltime_resid_s__cal

Control for __vclock: the same memory on a calendar clock (half-life 10 sessions).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.33** |
| Sharpe, gross, unsmoothed | 1.16 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.08 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.38 / 1.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.30 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.76 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.59 |
| Sharpe, net, traded one session later | 0.65 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 1.21% |
| daily turnover | 6.1% |
| cost-model cost a year | 1.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / 1.04% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.33 | 1.31 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 1.16 | 1.03 |
| residual Sharpe after momentum and reversal | 1.08 | 1.22 |
| Sharpe, gross, returns clipped at ±30% | 1.38 | 1.34 |
| rank IC x 100 | 0.13 | 0.14 |
| IC t-stat | 1.30 | 1.39 |
| P&L t-stat, gross, unsmoothed | 2.76 | 2.63 |
| Sharpe, gross, best-net half-life | 1.22 | 1.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 | 0.78 |
| best-net half-life | 40 | 40 |
| style R² | 0.27 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.33 | **1.08** | -0.00 | 0.26 | 0.28 |
| unsmoothed (h0) | 1.16 | 0.84 | 0.05 | 0.49 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.30 | 0.06 | -0.08 | 0.04 | 0.22 | -0.14 | -0.37 | 0.01 | -0.26 | 0.11 | 0.18 | 0.13 | 0.11 | -0.00 | 0.27 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 1.16 | -1.80% | 4.26% | 33.8% |
| 2 | 0.19 | 1.26 | 0.38% | 1.96% | 15.5% |
| 5 | 0.46 | 1.32 | 0.87% | 1.37% | 10.9% |
| 10 | 0.59 | 1.33 | 1.06% | 1.09% | 8.7% |
| 20 | 0.66 | 1.30 | 1.19% | 0.90% | 7.2% |
| 40 | 0.67 | 1.22 | 1.21% | 0.77% | 6.1% |
| 60 | 0.63 | 1.15 | 1.16% | 0.70% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.15 | 0.16 | 0.13 | 0.13 | 0.16 | 0.14 | 0.16 | 0.13 | 0.16 | 0.17 | 0.14 | 0.15 | 0.09 | 0.09 | 0.08 | 0.06 | 0.04 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 2.00 | 0.97 | 2.59 | -1.42 | 2.57 | 1.87 |
| 2013 | 0.19 | 0.81 | -0.59 | 0.87 | -3.73 | 0.51 | -0.41 |
| 2014 | 0.09 | 0.09 | -0.82 | 0.17 | -2.76 | 0.43 | -0.24 |
| 2015 | 0.11 | -0.36 | -1.37 | 1.35 | -1.93 | -1.18 | -1.81 |
| 2016 | -0.09 | 1.49 | 0.58 | 0.27 | -2.85 | 1.96 | 1.27 |
| 2017 | 0.29 | 2.29 | 1.18 | 1.49 | -2.42 | 2.56 | 1.77 |
| 2018 | 0.16 | 0.34 | -0.64 | 2.32 | -0.90 | -0.70 | -1.33 |
| 2019 | -0.27 | 2.08 | 1.05 | -0.09 | -3.46 | 2.90 | 2.19 |
| 2020 | 0.37 | 2.09 | 1.72 | 1.90 | 1.09 | 1.74 | 1.42 |
| 2021 | 0.19 | 2.37 | 1.72 | 1.90 | 0.13 | 1.82 | 1.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.33

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.38 (return a year 2.41% against 2.40%).
- Against the market: long side 1.15% a year (Sharpe 1.16), short side 1.27% (Sharpe 1.35; positive = its names lagged the market); long share 48%. Raw: long 9.01%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.81% | 0.97 | 0.33 |
| mid | 39% | 0.93% | 1.07 | 0.33 |
| high | 28% | 0.67% | 0.74 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.035% | 1.4% | 2517 |
| INSM@2004-01-02 | INSM | 0.030% | 1.2% | 2016 |
| WWE@2004-01-02 | WWE | -0.024% | -1.0% | 2517 |
| IMMU@2004-01-02 |  | 0.024% | 1.0% | 885 |
| TRUP@2014-07-18 | TRUP | -0.023% | -1.0% | 907 |
| NVAX@2004-01-02 | NVAX | 0.023% | 1.0% | 868 |
| MXWL@2004-01-02 | MXWL | -0.023% | -0.9% | 901 |
| AER@2006-11-21 | AER | 0.023% | 0.9% | 2517 |
| CLVS@2011-11-16 | CLVS | -0.022% | -0.9% | 1796 |
| MRNA@2018-12-07 | MRNA | 0.022% | 0.9% | 486 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00073 | 295.4% | -0.2143% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 230.9% | -0.1812% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00094 | 193.5% | -0.1809% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00104 | 171.6% | 0.1784% | 0.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00142 | 95.9% | 0.1362% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00088 | 130.4% | 0.1154% | 0.5% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00187 | 59.9% | 0.1119% | 0.5% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00178 | 62.5% | 0.1114% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00107 | 95.1% | -0.1015% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00081 | 119.6% | 0.0971% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.16

- Top 1% of name-days: 66% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 2.73% against 2.72%).
- Against the market: long side 1.50% a year (Sharpe 1.23), short side 1.22% (Sharpe 1.01; positive = its names lagged the market); long share 55%. Raw: long 9.38%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.80% | 0.85 | 0.33 |
| mid | 39% | 1.06% | 1.00 | 0.33 |
| high | 31% | 0.85% | 0.86 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.040% | 1.5% | 2011 |
| VECO@2004-01-02 | VECO | 0.030% | 1.1% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.029% | 1.1% | 2253 |
| MXWL@2004-01-02 | MXWL | -0.026% | -1.0% | 901 |
| GLNG@2004-01-02 | GLNG | 0.026% | 0.9% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.025% | -0.9% | 1556 |
| DSW@2005-06-29 | DBI | 0.025% | 0.9% | 2075 |
| HA@2004-01-02 | HA | -0.025% | -0.9% | 2331 |
| TK@2004-01-02 | TK | -0.024% | -0.9% | 1742 |
| TEX@2004-01-02 | TEX | 0.023% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00092 | 170.8% | 0.1571% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00073 | 193.5% | -0.1404% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00107 | 119.6% | 0.1275% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00054 | 230.9% | -0.1246% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00039 | 295.4% | -0.1162% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00086 | 130.4% | 0.1120% | 0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00083 | 130.0% | -0.1083% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00107 | 95.1% | -0.1017% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00069 | 145.0% | 0.0994% | 0.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00111 | -87.3% | -0.0970% | -0.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.06 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **9,410**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
