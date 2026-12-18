# r2_sh14_rally_shorted_divergence__xeaq

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (21, 126), T from q* without the earnings-reaction days (rows a .. a+4 of every release blanked; XS19).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.56 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.72 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.40 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 49% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / 0.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.54 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.21 | 0.17 |
| residual Sharpe after momentum and reversal | 0.56 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.60 |
| rank IC x 100 | 0.02 | 0.00 |
| IC t-stat | 0.40 | 0.00 |
| P&L t-stat, gross, unsmoothed | 0.65 | 0.55 |
| Sharpe, gross, best-net half-life | 0.64 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.67 | **0.56** | 0.02 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.21 | 0.05 | 0.02 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.11 | 0.04 | 0.02 | -0.03 | 0.12 | 0.03 | -0.14 | -0.10 | 0.11 | -0.02 | 0.01 | -0.04 | 0.02 | 0.06 | 0.10 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.61 | 0.21 | -3.96% | 3.93% | 31.2% |
| 2 | -1.71 | 0.35 | -1.90% | 2.03% | 16.1% |
| 5 | -1.02 | 0.51 | -1.12% | 1.43% | 11.4% |
| 10 | -0.61 | 0.61 | -0.66% | 1.08% | 8.6% |
| 20 | -0.31 | 0.67 | -0.33% | 0.81% | 6.4% |
| 40 | -0.10 | 0.67 | -0.11% | 0.64% | 5.1% |
| 60 | -0.04 | 0.64 | -0.05% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.03 | 0.06 | 0.07 | 0.05 | 0.05 | 0.07 | 0.08 | 0.09 | 0.10 | 0.09 | 0.06 | 0.11 | 0.13 | 0.14 | 0.10 | 0.08 | 0.08 | 0.10 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 1.23 | 0.29 | 0.60 | -4.13 | 1.50 | 0.65 |
| 2013 | 0.25 | -0.08 | -1.02 | 1.60 | -3.57 | -0.48 | -1.32 |
| 2014 | 0.23 | 1.07 | 0.09 | 0.72 | -3.97 | 0.67 | -0.17 |
| 2015 | 0.01 | -0.77 | -1.56 | 0.45 | -3.86 | -0.92 | -1.62 |
| 2016 | -0.16 | 1.46 | 0.64 | -1.01 | -5.07 | 1.77 | 1.03 |
| 2017 | -0.11 | 1.36 | 0.50 | 1.68 | -2.72 | 1.78 | 1.03 |
| 2018 | 0.07 | 1.87 | 1.04 | 1.15 | -2.83 | 1.73 | 0.99 |
| 2019 | -0.05 | 0.49 | -0.42 | -1.24 | -4.99 | 0.53 | -0.30 |
| 2020 | -0.21 | -0.49 | -1.01 | -0.64 | -3.22 | -0.65 | -1.11 |
| 2021 | 0.15 | 1.49 | 0.85 | 0.05 | -3.08 | 1.44 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.67

- Top 1% of name-days: 33% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 0.80% against 0.77%).
- Against the market: long side 0.16% a year (Sharpe 0.15), short side 0.64% (Sharpe 0.65; positive = its names lagged the market); long share 20%. Raw: long 8.01%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.01% | -0.02 | 0.32 |
| mid | 54% | 0.42% | 0.57 | 0.34 |
| high | 48% | 0.37% | 0.56 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | -0.042% | -5.5% | 1748 |
| CLR@2007-05-15 | CLR | -0.042% | -5.4% | 2517 |
| X@2004-01-02 | X | 0.038% | 4.9% | 2517 |
| AGIO@2013-07-24 | AGIO | 0.036% | 4.7% | 1854 |
| APPY@2007-08-28 | RIOT | -0.036% | -4.6% | 411 |
| PRTA@2012-12-21 | PRTA | -0.032% | -4.2% | 1897 |
| SEDG@2015-03-26 | SEDG | 0.032% | 4.1% | 1435 |
| APA@2004-01-02 | APA | -0.031% | -4.1% | 2496 |
| PTC@2004-01-02 | PAR | 0.030% | 3.9% | 428 |
| BLDP@2004-01-02 | BLDP | 0.029% | 3.8% | 511 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00199 | 87.3% | 0.1735% | 2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00114 | 145.0% | -0.1646% | -2.1% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00280 | -48.4% | 0.1354% | 1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00088 | 151.2% | 0.1332% | 1.7% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.00363 | -35.8% | 0.1302% | 1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00055 | 230.9% | 0.1261% | 1.6% |  |
| 2021-02-08 | APPY@2007-08-28 | RIOT | -0.00312 | 40.2% | -0.1254% | -1.6% |  |
| 2013-06-04 | ET@2012-03-22 | ET | -0.00228 | 52.4% | -0.1196% | -1.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00139 | 85.3% | 0.1184% | 1.5% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00126 | 92.4% | -0.1164% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: 72% of the gross P&L (13% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.32% against 0.23%).
- Against the market: long side -0.60% a year (Sharpe -0.38), short side 0.84% (Sharpe 0.50; positive = its names lagged the market); long share -255%. Raw: long 7.27%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -126% | -0.29% | -0.40 | 0.32 |
| mid | 134% | 0.31% | 0.45 | 0.34 |
| high | 92% | 0.21% | 0.33 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLT@2004-01-02 | POLY | 0.031% | 13.6% | 2517 |
| STRP@2013-08-01 |  | 0.031% | 13.4% | 550 |
| TRGP@2010-12-07 | TRGP | -0.029% | -12.8% | 2517 |
| DERM@2014-10-03 |  | 0.029% | 12.6% | 741 |
| BLNK@2018-02-14 | BLNK | -0.026% | -11.4% | 322 |
| CLR@2007-05-15 | CLR | -0.026% | -11.4% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.025% | 11.1% | 1812 |
| ARWR@2004-09-03 | ARWR | -0.025% | -11.0% | 1401 |
| NVAX@2004-01-02 | NVAX | 0.025% | 10.9% | 929 |
| SEAS@2013-04-19 | SEAS | 0.025% | 10.7% | 1918 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00149 | 193.5% | -0.2887% | -12.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00078 | 295.4% | -0.2319% | -10.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00097 | 230.9% | -0.2237% | -9.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00125 | 120.1% | -0.1503% | -6.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00110 | 134.8% | 0.1481% | 6.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00087 | 151.2% | 0.1319% | 5.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00075 | 172.2% | 0.1289% | 5.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00069 | 168.1% | -0.1167% | -5.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00103 | 108.3% | -0.1114% | -4.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00097 | 112.4% | 0.1093% | 4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.02 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **53,804**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
