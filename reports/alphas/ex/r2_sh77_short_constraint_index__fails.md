# r2_sh77_short_constraint_index__fails

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; fails only (components 1-3), one definition for 2012-2023.

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.56 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 12% / -18% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.52 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / -0.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.15 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.38 | 0.11 |
| residual Sharpe after momentum and reversal | 0.56 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.24 |
| rank IC x 100 | 0.15 | 0.56 |
| IC t-stat | 1.52 | 3.28 |
| P&L t-stat, gross, unsmoothed | 1.15 | 0.32 |
| Sharpe, gross, best-net half-life | 0.42 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.66 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.42 | **0.56** | -0.09 | -0.03 | 0.05 |
| unsmoothed (h0) | 0.38 | 0.45 | -0.09 | 0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.04 | -0.40 | -0.12 | 0.24 | -0.69 | -0.19 | 0.01 | -0.11 | 0.12 | 0.19 | 0.22 | 0.33 | 0.16 | -0.29 | 0.66 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.38 | -0.06% | 0.57% | 4.5% |
| 2 | 0.03 | 0.38 | 0.05% | 0.44% | 3.5% |
| 5 | 0.06 | 0.38 | 0.12% | 0.38% | 3.1% |
| 10 | 0.08 | 0.38 | 0.16% | 0.35% | 2.7% |
| 20 | 0.11 | 0.40 | 0.22% | 0.32% | 2.5% |
| 40 | 0.14 | 0.41 | 0.28% | 0.30% | 2.4% |
| 60 | 0.16 | 0.42 | 0.32% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.16 | 0.16 | 0.16 | 0.16 | 0.17 | 0.16 | 0.16 | 0.16 | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 0.97 | 0.64 | 1.53 | 1.02 | 0.97 | 0.64 |
| 2013 | -0.04 | -0.48 | -0.84 | -0.51 | -1.11 | -0.48 | -0.84 |
| 2014 | 0.02 | 1.46 | 1.10 | 1.18 | 0.60 | 1.46 | 1.10 |
| 2015 | 0.20 | 1.41 | 1.08 | 1.03 | 0.53 | 1.41 | 1.08 |
| 2016 | 0.84 | 3.16 | 2.87 | 3.27 | 2.82 | 3.16 | 2.87 |
| 2017 | 0.06 | 0.42 | 0.09 | 0.58 | 0.09 | 0.42 | 0.09 |
| 2018 | -0.08 | -0.34 | -0.67 | 0.13 | -0.39 | -0.34 | -0.67 |
| 2019 | 0.20 | 0.71 | 0.37 | 0.98 | 0.46 | 0.71 | 0.37 |
| 2020 | -0.85 | -1.89 | -2.07 | -2.21 | -2.48 | -1.89 | -2.07 |
| 2021 | 0.67 | 1.28 | 1.07 | 0.72 | 0.40 | 1.28 | 1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.42

- Top 1% of name-days: 29% of the gross P&L (12% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.83% against 0.86%).
- Against the market: long side 0.86% a year (Sharpe 0.70), short side -0.02% (Sharpe -0.02; positive = its names lagged the market); long share 103%. Raw: long 8.74%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 316% | 2.73% | 0.96 | 0.36 |
| mid | -112% | -0.97% | -0.67 | 0.33 |
| high | -104% | -0.90% | -0.65 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.069% | -8.0% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.044% | 5.2% | 1911 |
| CD@2004-01-02 | CAR | -0.038% | -4.4% | 2517 |
| CNAC@2017-08-10 | DMTK | -0.034% | -3.9% | 213 |
| ATKR@2016-06-10 | ATKR | 0.032% | 3.7% | 1155 |
| ENSG@2007-11-09 | ENSG | 0.032% | 3.7% | 2517 |
| SZI@2004-05-12 | XPO | -0.031% | -3.6% | 2370 |
| CDIS@2004-01-02 | HLX | -0.030% | -3.5% | 1968 |
| SQ@2015-11-19 | SQ | -0.030% | -3.5% | 1279 |
| SEDG@2015-03-26 | SEDG | -0.030% | -3.5% | 1449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00115 | 171.6% | -0.1981% | -2.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00063 | 281.1% | 0.1766% | 2.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00116 | 130.4% | 0.1516% | 1.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00167 | 83.0% | 0.1384% | 1.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00161 | 84.2% | 0.1354% | 1.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00104 | 110.5% | -0.1148% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00048 | 230.9% | 0.1101% | 1.3% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00157 | 62.9% | 0.0987% | 1.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00091 | 101.1% | 0.0923% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00063 | 145.0% | 0.0915% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: 7% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.79% against 0.76%).
- Against the market: long side 0.78% a year (Sharpe 0.64), short side -0.07% (Sharpe -0.07; positive = its names lagged the market); long share 110%. Raw: long 8.66%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 337% | 2.55% | 0.94 | 0.35 |
| mid | -114% | -0.86% | -0.66 | 0.33 |
| high | -123% | -0.93% | -0.68 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.062% | -8.2% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.036% | 4.7% | 1742 |
| PRTA@2012-12-21 | PRTA | 0.034% | 4.5% | 1911 |
| CD@2004-01-02 | CAR | -0.033% | -4.3% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.030% | 4.0% | 2517 |
| AIR@2004-01-02 | AIR | 0.029% | 3.8% | 2517 |
| DAR@2004-01-02 | DAR | 0.029% | 3.8% | 2517 |
| SQ@2015-11-19 | SQ | -0.028% | -3.7% | 1279 |
| TTEC@2004-01-02 | TTEC | 0.028% | 3.6% | 2517 |
| ENSG@2007-11-09 | ENSG | 0.027% | 3.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 230.9% | 0.2145% | 2.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00145 | 146.0% | 0.2122% | 2.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00099 | 171.6% | -0.1695% | -2.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00122 | 130.4% | 0.1595% | 2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00070 | 193.5% | -0.1352% | -1.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00042 | 281.1% | 0.1188% | 1.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00132 | 84.2% | 0.1111% | 1.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00132 | 83.0% | 0.1096% | 1.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00085 | 119.6% | 0.1021% | 1.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00113 | -89.9% | -0.1014% | -1.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.19 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **75,532**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
