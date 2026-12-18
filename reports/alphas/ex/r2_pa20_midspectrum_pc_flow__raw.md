# r2_pa20_midspectrum_pc_flow__raw

The 2-session return of the stock explained by PCs 16-60 (sum B_ik f_k, no per-factor sd).

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.02 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.08 / -0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5916% / 17% / -997% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.28 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.98 |
| Sharpe, net, traded one session later | -0.89 |
| Sharpe, net of the cost model ($100M) | -2.91 |
| annual return, net of 5 bps | -1.97% |
| daily turnover | 13.5% |
| cost-model cost a year | 5.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.14% / 0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | -0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.44 | -0.49 |
| residual Sharpe after momentum and reversal | 0.02 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.05 |
| rank IC x 100 | -0.02 | -0.05 |
| IC t-stat | -0.28 | -0.77 |
| P&L t-stat, gross, unsmoothed | -1.49 | -1.72 |
| Sharpe, gross, best-net half-life | -0.01 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 | -0.83 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.01 | **0.02** | 0.19 | -0.13 | 0.25 |
| unsmoothed (h0) | -0.44 | -0.17 | -0.02 | -0.14 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.17 | 0.00 | 0.02 | -0.05 | -0.06 | 0.40 | 0.21 | 0.06 | 0.24 | -0.12 | -0.20 | -0.08 | -0.09 | 0.08 | 0.26 | -1.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.91 | -0.44 | -12.67% | 11.72% | 93.0% |
| 2 | -4.71 | -0.55 | -8.40% | 7.17% | 56.9% |
| 5 | -3.40 | -0.53 | -6.16% | 4.96% | 39.4% |
| 10 | -2.66 | -0.48 | -4.75% | 3.64% | 28.9% |
| 20 | -1.93 | -0.33 | -3.51% | 2.66% | 21.1% |
| 40 | -1.31 | -0.15 | -2.52% | 1.97% | 15.7% |
| 60 | -0.98 | -0.01 | -1.97% | 1.70% | 13.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.06 | -0.01 | -0.05 | -0.06 | 0.02 | 0.01 | -0.08 | -0.03 | 0.05 | 0.05 | -0.01 | 0.01 | 0.11 | 0.11 | 0.07 | 0.07 | 0.07 | -0.07 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 0.10 | -1.16 | -1.04 | -12.03 | 0.10 | -1.16 |
| 2013 | -0.09 | 1.03 | -0.21 | -0.80 | -12.29 | 1.03 | -0.21 |
| 2014 | 0.25 | 0.51 | -0.69 | 1.17 | -8.95 | 0.51 | -0.69 |
| 2015 | 0.15 | 0.56 | -0.52 | 0.40 | -7.87 | 0.56 | -0.52 |
| 2016 | 0.03 | -1.13 | -2.39 | -0.78 | -8.76 | -1.13 | -2.39 |
| 2017 | 0.02 | -0.12 | -1.44 | -0.32 | -9.87 | -0.12 | -1.44 |
| 2018 | -0.19 | 1.89 | 0.84 | -1.29 | -10.29 | 1.89 | 0.84 |
| 2019 | 0.11 | -0.39 | -1.42 | 0.88 | -7.80 | -0.39 | -1.42 |
| 2020 | -0.33 | -1.34 | -1.93 | -1.46 | -5.69 | -1.34 | -1.93 |
| 2021 | 0.00 | 0.05 | -0.73 | -0.33 | -6.23 | 0.05 | -0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.01

- Top 1% of name-days: 5916% of the gross P&L (17% of the absolute contributions); top 10 names: -997%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.15% against -0.02%).
- Against the market: long side -0.14% a year (Sharpe -0.09), short side 0.13% (Sharpe 0.09; positive = its names lagged the market); long share 1072%. Raw: long 7.72%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -219% | 0.05% | 0.04 | 0.36 |
| mid | -867% | 0.19% | 0.17 | 0.34 |
| high | 1186% | -0.26% | -0.26 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DVAX@2004-02-19 | DVAX | 0.066% | -297.5% | 996 |
| GME@2004-01-02 | GME | 0.064% | -286.5% | 2283 |
| SDRL@2010-04-15 | SDRL | 0.060% | -272.8% | 1150 |
| SRNE@2013-10-25 | SRNE | -0.055% | 248.9% | 875 |
| MRTX@2013-07-15 | MRTX | 0.052% | -233.7% | 1107 |
| CLN@2004-01-02 | CLSN | -0.051% | 230.4% | 20 |
| ATOS@2012-11-08 | ATOS | -0.048% | 218.2% | 17 |
| ENDP@2004-01-02 | ENDP | 0.046% | -207.1% | 1942 |
| MVIS@2004-01-02 | MVIS | 0.045% | -203.8% | 228 |
| CWEI@2004-01-02 |  | 0.043% | -192.7% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00490 | -81.2% | -0.3974% | 179.5% | yes |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00544 | 68.6% | 0.3730% | -168.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00232 | 145.0% | -0.3366% | 152.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00110 | 295.4% | -0.3260% | 147.2% |  |
| 2019-08-13 | BE@2018-07-25 | BE | -0.00748 | -42.5% | 0.3178% | -143.5% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | 0.00986 | 31.8% | 0.3140% | -141.8% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00716 | 43.1% | -0.3084% | 139.3% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00774 | 37.8% | 0.2924% | -132.1% |  |
| 2020-11-05 | ACTY@2004-02-05 | PEIX | -0.00987 | 26.4% | -0.2608% | 117.8% |  |
| 2021-06-09 | IPOC@2020-06-12 | CLOV | 0.01071 | -23.6% | -0.2529% | 114.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.44

- Top 1% of name-days: 86% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe -0.38 (return a year -0.60% against -0.70%).
- Against the market: long side -0.59% a year (Sharpe -0.53), short side -0.10% (Sharpe -0.09; positive = its names lagged the market); long share 85%. Raw: long 7.29%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -36% | 0.25% | 0.27 | 0.35 |
| mid | 69% | -0.48% | -0.53 | 0.34 |
| high | 67% | -0.47% | -0.58 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.047% | 6.7% | 1501 |
| OSTK@2004-01-02 | OSTK | 0.043% | -6.1% | 2171 |
| CVNA@2017-04-28 | CVNA | -0.039% | 5.6% | 900 |
| ICPT@2012-10-11 | ICPT | -0.037% | 5.3% | 2008 |
| TSRO@2012-06-28 | TSRO | 0.034% | -4.9% | 1363 |
| AERI@2013-10-25 | AERI | -0.033% | 4.7% | 1719 |
| NVAX@2004-01-02 | NVAX | 0.033% | -4.7% | 955 |
| SNCR@2006-06-15 | SNCR | 0.032% | -4.6% | 1602 |
| RVNC@2014-02-06 | RVNC | -0.031% | 4.4% | 1509 |
| BLUE@2013-06-19 | BLUE | 0.031% | -4.4% | 1866 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00086 | 281.1% | -0.2419% | 3.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00109 | 170.8% | -0.1856% | 2.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00109 | 151.2% | -0.1653% | 2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00092 | 168.1% | -0.1552% | 2.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00106 | 130.4% | -0.1377% | 2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00053 | 230.9% | -0.1215% | 1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00073 | 145.0% | -0.1065% | 1.5% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00128 | -82.8% | 0.1057% | -1.5% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00080 | 130.0% | 0.1043% | -1.5% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00147 | 70.5% | -0.1037% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.01 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **36,836**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
