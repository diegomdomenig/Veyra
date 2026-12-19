# r2_sh77_short_constraint_index__c4_dry

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; component 4 alone: -xz(max(-M_21(a), 0) * 1(fd_42 > 0)), shorting fell while fails were present (doubt test).

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.51 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.40 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -126% / 15% / -38% |
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -0.71 |
| IC t-stat (Newey-West, 10 lags) | -2.31 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0035 / -2.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 0.08% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.09 | 0.01 |
| residual Sharpe after momentum and reversal | 0.51 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.27 |
| rank IC x 100 | -0.35 | -0.07 |
| IC t-stat | -2.31 | -0.67 |
| P&L t-stat, gross, unsmoothed | 0.27 | 0.02 |
| Sharpe, gross, best-net half-life | 0.40 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.51** | -0.08 | -0.02 | 0.03 |
| unsmoothed (h0) | 0.09 | 0.12 | -0.03 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.03 | -0.33 | -0.09 | 0.20 | -0.62 | -0.15 | 0.00 | -0.03 | 0.04 | 0.13 | 0.16 | 0.27 | 0.11 | -0.21 | 0.52 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | 0.09 | -1.83% | 1.73% | 13.7% |
| 2 | -0.72 | 0.10 | -1.19% | 1.12% | 8.9% |
| 5 | -0.57 | 0.10 | -0.97% | 0.89% | 7.1% |
| 10 | -0.40 | 0.17 | -0.69% | 0.74% | 5.8% |
| 20 | -0.17 | 0.29 | -0.32% | 0.59% | 4.7% |
| 40 | -0.00 | 0.38 | -0.01% | 0.48% | 3.8% |
| 60 | 0.06 | 0.40 | 0.12% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.35 | -0.37 | -0.40 | -0.41 | -0.41 | -0.35 | -0.32 | -0.32 | -0.34 | -0.34 | -0.36 | -0.38 | -0.40 | -0.41 | -0.43 | -0.46 | -0.45 | -0.42 | -0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | 0.82 | 0.45 | -0.11 | -1.44 | 0.82 | 0.45 |
| 2013 | -0.40 | -0.71 | -1.16 | -0.71 | -2.21 | -0.71 | -1.16 |
| 2014 | -0.55 | 1.63 | 1.18 | -0.19 | -1.73 | 1.63 | 1.18 |
| 2015 | -1.26 | 2.67 | 2.23 | 1.20 | -0.18 | 2.67 | 2.23 |
| 2016 | 0.08 | 2.10 | 1.71 | 2.11 | 0.82 | 2.10 | 1.71 |
| 2017 | -0.27 | -0.24 | -0.64 | -0.67 | -1.93 | -0.24 | -0.64 |
| 2018 | -0.03 | -0.53 | -0.95 | 1.30 | -0.03 | -0.53 | -0.95 |
| 2019 | -0.04 | 1.31 | 0.89 | 0.90 | -0.37 | 1.31 | 0.89 |
| 2020 | 0.07 | -1.66 | -1.91 | -2.22 | -3.14 | -1.66 | -1.91 |
| 2021 | -0.83 | 0.67 | 0.43 | 0.33 | -0.61 | 0.67 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: -126% of the gross P&L (15% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.79% against 0.81%).
- Against the market: long side 0.71% a year (Sharpe 0.65), short side 0.08% (Sharpe 0.04; positive = its names lagged the market); long share 90%. Raw: long 8.58%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 293% | 2.36% | 0.98 | 0.35 |
| mid | -66% | -0.53% | -0.38 | 0.34 |
| high | -127% | -1.02% | -0.83 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.073% | -9.1% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.056% | 7.0% | 1762 |
| X@2004-01-02 | X | -0.056% | -7.0% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.053% | -6.6% | 1449 |
| IMMU@2004-01-02 |  | -0.053% | -6.6% | 926 |
| AGIO@2013-07-24 | AGIO | -0.049% | -6.1% | 1868 |
| Z@2011-07-20 | Z | -0.042% | -5.2% | 2391 |
| SNAP@2017-03-02 | SNAP | -0.042% | -5.2% | 967 |
| PRTA@2012-12-21 | PRTA | 0.041% | 5.1% | 1911 |
| ERI@2014-09-22 | CZR | -0.040% | -4.9% | 1177 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00188 | 199.7% | -0.3758% | -4.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00122 | 281.1% | 0.3418% | 4.3% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00356 | 86.9% | -0.3094% | -3.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00326 | 85.8% | -0.2800% | -3.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00198 | 130.0% | -0.2568% | -3.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00173 | 140.1% | 0.2424% | 3.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00080 | 295.4% | 0.2361% | 2.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00237 | 87.3% | -0.2073% | -2.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00263 | 76.3% | -0.2005% | -2.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00138 | 145.0% | 0.2001% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: -1520% of the gross P&L (16% of the absolute contributions); top 10 names: -120%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.01% against 0.15%).
- Against the market: long side 0.26% a year (Sharpe 0.20), short side -0.12% (Sharpe -0.06; positive = its names lagged the market); long share 186%. Raw: long 8.13%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1064% | 1.55% | 0.92 | 0.32 |
| mid | -620% | -0.90% | -0.80 | 0.36 |
| high | -345% | -0.50% | -0.48 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGIO@2013-07-24 | AGIO | -0.063% | -43.1% | 1868 |
| AMC@2013-12-18 | AMC | 0.063% | 42.9% | 1447 |
| STRP@2013-08-01 |  | -0.051% | -35.2% | 565 |
| FD@2004-01-02 | M | 0.050% | 34.5% | 2496 |
| NTLA@2016-05-06 | NTLA | -0.045% | -31.1% | 1048 |
| ASPS@2009-08-10 | ASPS | 0.045% | 30.9% | 2223 |
| PANL@2004-01-02 | OLED | -0.044% | -30.4% | 2517 |
| DDS@2004-01-02 | DDS | -0.043% | -29.7% | 2517 |
| GHQ@2008-03-20 | IRDM | -0.043% | -29.6% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.043% | -29.6% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00091 | 295.4% | 0.2678% | 18.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00117 | 199.7% | -0.2330% | -16.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00174 | 114.4% | -0.1987% | -13.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00205 | 95.2% | 0.1948% | 13.4% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00175 | 108.3% | -0.1897% | -13.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00120 | 151.2% | -0.1815% | -12.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00182 | 99.8% | -0.1814% | -12.5% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00203 | 82.2% | -0.1671% | -11.5% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00187 | 86.9% | -0.1626% | -11.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00130 | 124.5% | -0.1615% | -11.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.33 | -0.31 |

## Trials

Trials in this window, every evaluation counted: **75,812**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
