# r2_sh77_short_constraint_index__nosir

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; components 1-5 (no short interest), one definition for 2012-2023.

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.57 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 12% / -10% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.56 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / -0.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.16 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.35 | 0.10 |
| residual Sharpe after momentum and reversal | 0.57 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.24 |
| rank IC x 100 | 0.15 | 0.53 |
| IC t-stat | 1.56 | 3.26 |
| P&L t-stat, gross, unsmoothed | 1.05 | 0.28 |
| Sharpe, gross, best-net half-life | 0.43 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.66 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.57** | -0.09 | -0.03 | 0.05 |
| unsmoothed (h0) | 0.35 | 0.41 | -0.08 | 0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.04 | -0.39 | -0.13 | 0.24 | -0.69 | -0.18 | 0.01 | -0.10 | 0.11 | 0.19 | 0.21 | 0.32 | 0.16 | -0.28 | 0.66 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.35 | -0.27% | 0.68% | 5.4% |
| 2 | -0.04 | 0.35 | -0.08% | 0.50% | 3.9% |
| 5 | 0.01 | 0.36 | 0.02% | 0.42% | 3.3% |
| 10 | 0.05 | 0.37 | 0.10% | 0.37% | 2.9% |
| 20 | 0.10 | 0.39 | 0.18% | 0.33% | 2.6% |
| 40 | 0.14 | 0.42 | 0.27% | 0.30% | 2.4% |
| 60 | 0.16 | 0.43 | 0.32% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.16 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.16 | 0.16 | 0.17 | 0.17 | 0.16 | 0.16 | 0.16 | 0.17 | 0.17 | 0.16 | 0.17 | 0.16 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 0.97 | 0.63 | 1.46 | 0.87 | 0.97 | 0.63 |
| 2013 | -0.08 | -0.54 | -0.91 | -0.74 | -1.46 | -0.54 | -0.91 |
| 2014 | 0.00 | 1.42 | 1.04 | 1.03 | 0.33 | 1.42 | 1.04 |
| 2015 | 0.17 | 1.56 | 1.21 | 0.94 | 0.33 | 1.56 | 1.21 |
| 2016 | 0.86 | 3.16 | 2.86 | 3.30 | 2.76 | 3.16 | 2.86 |
| 2017 | 0.03 | 0.41 | 0.07 | 0.45 | -0.12 | 0.41 | 0.07 |
| 2018 | -0.00 | -0.25 | -0.59 | 0.38 | -0.22 | -0.25 | -0.59 |
| 2019 | 0.23 | 0.88 | 0.54 | 1.13 | 0.53 | 0.88 | 0.54 |
| 2020 | -0.82 | -1.91 | -2.10 | -2.26 | -2.57 | -1.91 | -2.10 |
| 2021 | 0.63 | 1.24 | 1.02 | 0.60 | 0.22 | 1.24 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: 37% of the gross P&L (12% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.83% against 0.87%).
- Against the market: long side 0.87% a year (Sharpe 0.70), short side -0.02% (Sharpe -0.03; positive = its names lagged the market); long share 103%. Raw: long 8.74%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 318% | 2.75% | 0.97 | 0.36 |
| mid | -112% | -0.97% | -0.68 | 0.32 |
| high | -106% | -0.92% | -0.66 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.068% | -7.8% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.044% | 5.1% | 1911 |
| CD@2004-01-02 | CAR | -0.035% | -4.1% | 2517 |
| CNAC@2017-08-10 | DMTK | -0.034% | -3.9% | 213 |
| ENSG@2007-11-09 | ENSG | 0.032% | 3.7% | 2517 |
| ATKR@2016-06-10 | ATKR | 0.032% | 3.7% | 1155 |
| CDIS@2004-01-02 | HLX | -0.030% | -3.5% | 1968 |
| SZI@2004-05-12 | XPO | -0.030% | -3.5% | 2370 |
| SEDG@2015-03-26 | SEDG | -0.029% | -3.4% | 1449 |
| WD@2010-12-15 | WD | 0.029% | 3.3% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00110 | 171.6% | -0.1896% | -2.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00061 | 281.1% | 0.1712% | 2.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00117 | 130.4% | 0.1526% | 1.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00166 | 83.0% | 0.1380% | 1.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00161 | 84.2% | 0.1352% | 1.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00099 | 110.5% | -0.1091% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00044 | 230.9% | 0.1019% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00070 | 145.0% | 0.1016% | 1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00072 | 140.1% | 0.1011% | 1.2% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00160 | 62.9% | 0.1008% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: -0% of the gross P&L (11% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.66% against 0.66%).
- Against the market: long side 0.78% a year (Sharpe 0.64), short side -0.16% (Sharpe -0.18; positive = its names lagged the market); long share 126%. Raw: long 8.66%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 378% | 2.51% | 0.94 | 0.35 |
| mid | -139% | -0.92% | -0.72 | 0.33 |
| high | -139% | -0.92% | -0.69 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.060% | -9.0% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.031% | 4.7% | 1742 |
| PRTA@2012-12-21 | PRTA | 0.031% | 4.6% | 1911 |
| CTRN@2005-05-18 | CTRN | 0.030% | 4.6% | 2517 |
| AIR@2004-01-02 | AIR | 0.030% | 4.6% | 2517 |
| DAR@2004-01-02 | DAR | 0.029% | 4.3% | 2517 |
| CD@2004-01-02 | CAR | -0.028% | -4.3% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.028% | -4.1% | 1449 |
| ENSG@2007-11-09 | ENSG | 0.027% | 4.1% | 2517 |
| TTEC@2004-01-02 | TTEC | 0.027% | 4.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00148 | 146.0% | 0.2167% | 3.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00088 | 230.9% | 0.2039% | 3.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 130.4% | 0.1569% | 2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00088 | 171.6% | -0.1508% | -2.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00040 | 281.1% | 0.1118% | 1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00057 | 193.5% | -0.1097% | -1.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00130 | 84.2% | 0.1094% | 1.7% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00128 | 83.0% | 0.1059% | 1.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00113 | -89.9% | -0.1017% | -1.5% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00083 | 119.6% | 0.0990% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.18 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **75,588**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
