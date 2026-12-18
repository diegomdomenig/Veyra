# r2_sh14_rally_shorted_divergence

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (s, l) = (21, 126), rank transform (the catalogue's construction).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.54 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.69 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 13% / -0% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.35 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 49% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / 0.58% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.50 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.25 | 0.23 |
| residual Sharpe after momentum and reversal | 0.54 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.56 |
| rank IC x 100 | 0.02 | 0.01 |
| IC t-stat | 0.35 | 0.15 |
| P&L t-stat, gross, unsmoothed | 0.77 | 0.73 |
| Sharpe, gross, best-net half-life | 0.62 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.64 | **0.54** | 0.02 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.25 | 0.09 | 0.02 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.12 | 0.05 | 0.01 | -0.03 | 0.12 | 0.03 | -0.13 | -0.11 | 0.12 | -0.01 | 0.01 | -0.03 | 0.01 | 0.05 | 0.10 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.50 | 0.25 | -3.88% | 3.90% | 31.0% |
| 2 | -1.70 | 0.34 | -1.88% | 2.01% | 16.0% |
| 5 | -1.03 | 0.50 | -1.12% | 1.42% | 11.3% |
| 10 | -0.64 | 0.58 | -0.69% | 1.07% | 8.5% |
| 20 | -0.35 | 0.62 | -0.38% | 0.80% | 6.4% |
| 40 | -0.13 | 0.64 | -0.15% | 0.63% | 5.0% |
| 60 | -0.05 | 0.62 | -0.06% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.04 | 0.06 | 0.04 | 0.05 | 0.06 | 0.05 | 0.06 | 0.10 | 0.11 | 0.08 | 0.11 | 0.11 | 0.13 | 0.09 | 0.07 | 0.08 | 0.09 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 1.29 | 0.35 | 0.64 | -3.93 | 1.59 | 0.74 |
| 2013 | 0.26 | 0.07 | -0.87 | 1.57 | -3.46 | -0.32 | -1.15 |
| 2014 | 0.28 | 1.14 | 0.17 | 1.14 | -3.54 | 0.80 | -0.04 |
| 2015 | -0.05 | -0.70 | -1.48 | 0.11 | -4.14 | -0.88 | -1.57 |
| 2016 | -0.15 | 1.00 | 0.20 | -1.21 | -5.26 | 1.27 | 0.55 |
| 2017 | -0.08 | 1.24 | 0.39 | 1.53 | -2.73 | 1.68 | 0.94 |
| 2018 | 0.01 | 1.78 | 0.95 | 1.05 | -2.83 | 1.68 | 0.94 |
| 2019 | -0.08 | 0.32 | -0.56 | -1.45 | -5.12 | 0.41 | -0.40 |
| 2020 | -0.15 | -0.53 | -1.07 | -0.17 | -2.73 | -0.59 | -1.05 |
| 2021 | 0.14 | 1.65 | 1.00 | 0.22 | -2.86 | 1.60 | 1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.64

- Top 1% of name-days: 27% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 0.76% against 0.73%).
- Against the market: long side 0.15% a year (Sharpe 0.14), short side 0.61% (Sharpe 0.63; positive = its names lagged the market); long share 20%. Raw: long 7.99%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.11% | -0.15 | 0.32 |
| mid | 58% | 0.42% | 0.58 | 0.34 |
| high | 58% | 0.42% | 0.64 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | 0.043% | 5.8% | 2517 |
| AGIO@2013-07-24 | AGIO | 0.041% | 5.7% | 1854 |
| ESPR@2013-06-26 | ESPR | -0.041% | -5.6% | 1748 |
| CLR@2007-05-15 | CLR | -0.039% | -5.3% | 2517 |
| APPY@2007-08-28 | RIOT | -0.037% | -5.1% | 411 |
| SEDG@2015-03-26 | SEDG | 0.033% | 4.5% | 1435 |
| APA@2004-01-02 | APA | -0.031% | -4.3% | 2496 |
| PTC@2004-01-02 | PAR | 0.031% | 4.3% | 428 |
| PRTA@2012-12-21 | PRTA | -0.031% | -4.2% | 1897 |
| BLDP@2004-01-02 | BLDP | 0.029% | 4.0% | 511 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00198 | 87.3% | 0.1726% | 2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00114 | 145.0% | -0.1653% | -2.3% |  |
| 2013-06-04 | ET@2012-03-22 | ET | -0.00285 | 52.4% | -0.1493% | -2.0% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00279 | -48.4% | 0.1353% | 1.9% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.00365 | -35.8% | 0.1307% | 1.8% |  |
| 2021-02-08 | APPY@2007-08-28 | RIOT | -0.00309 | 40.2% | -0.1243% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00054 | 230.9% | 0.1236% | 1.7% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00129 | 92.4% | -0.1196% | -1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00079 | 151.2% | 0.1195% | 1.6% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | 0.00264 | 42.4% | 0.1118% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: 65% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.38% against 0.28%).
- Against the market: long side -0.56% a year (Sharpe -0.36), short side 0.85% (Sharpe 0.51; positive = its names lagged the market); long share -198%. Raw: long 7.30%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -87% | -0.24% | -0.33 | 0.32 |
| mid | 89% | 0.25% | 0.36 | 0.34 |
| high | 98% | 0.27% | 0.42 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLT@2004-01-02 | POLY | 0.030% | 10.9% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.030% | 10.7% | 2303 |
| PTCT@2013-06-20 | PTCT | 0.028% | 10.3% | 1812 |
| CYH@2004-01-02 | CYH | 0.027% | 10.0% | 1671 |
| TRGP@2010-12-07 | TRGP | -0.027% | -9.9% | 2517 |
| OMER@2009-10-08 | OMER | -0.027% | -9.9% | 1728 |
| CLR@2007-05-15 | CLR | -0.027% | -9.8% | 2517 |
| DERM@2014-10-03 |  | 0.027% | 9.7% | 741 |
| STRP@2013-08-01 |  | 0.027% | 9.6% | 551 |
| BLNK@2018-02-14 | BLNK | -0.026% | -9.6% | 322 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00148 | 193.5% | -0.2862% | -10.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00099 | 230.9% | -0.2290% | -8.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00075 | 295.4% | -0.2206% | -8.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00125 | 120.1% | -0.1501% | -5.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00109 | 134.8% | 0.1466% | 5.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00084 | 172.2% | 0.1452% | 5.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00081 | 151.2% | 0.1225% | 4.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00105 | 108.3% | -0.1139% | -4.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00066 | 168.1% | -0.1114% | -4.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00098 | 112.4% | 0.1099% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.01 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **51,914**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
