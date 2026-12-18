# r2_sh14_rally_shorted_divergence__ma

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; M_21(a) (the mean abnormal short ratio over the 21 sessions, SH12's a) in place of T (catalogue variant).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.25 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.32 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 14% / 43% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.24 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 49% |
| event IC (scored names only), mean / t-stat | -0.0008 / -1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -1.24 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.23 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.19 | 0.18 |
| residual Sharpe after momentum and reversal | 0.25 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.18 |
| rank IC x 100 | 0.01 | -0.02 |
| IC t-stat | 0.24 | -0.31 |
| P&L t-stat, gross, unsmoothed | 0.60 | 0.58 |
| Sharpe, gross, best-net half-life | 0.33 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **0.25** | 0.02 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.19 | 0.06 | 0.02 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.16 | 0.05 | -0.00 | -0.00 | 0.07 | 0.03 | -0.09 | -0.11 | 0.14 | 0.03 | -0.01 | -0.04 | -0.02 | 0.02 | 0.10 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.78 | 0.19 | -4.05% | 4.01% | 31.8% |
| 2 | -1.96 | 0.18 | -2.16% | 2.10% | 16.7% |
| 5 | -1.36 | 0.25 | -1.49% | 1.51% | 12.0% |
| 10 | -1.04 | 0.26 | -1.15% | 1.18% | 9.4% |
| 20 | -0.82 | 0.24 | -0.90% | 0.92% | 7.3% |
| 40 | -0.56 | 0.30 | -0.65% | 0.74% | 5.9% |
| 60 | -0.43 | 0.33 | -0.52% | 0.66% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.02 | 0.05 | 0.07 | 0.07 | 0.04 | 0.04 | 0.03 | 0.05 | 0.06 | 0.07 | 0.06 | 0.09 | 0.09 | 0.15 | 0.10 | 0.08 | 0.07 | 0.08 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | -0.01 | -0.91 | -0.66 | -5.27 | -0.01 | -0.91 |
| 2013 | 0.16 | -0.12 | -1.00 | 1.44 | -3.58 | -0.12 | -1.00 |
| 2014 | 0.33 | 0.78 | -0.15 | 1.28 | -3.74 | 0.78 | -0.15 |
| 2015 | 0.18 | -0.28 | -1.06 | 1.23 | -3.37 | -0.28 | -1.06 |
| 2016 | 0.07 | 1.17 | 0.35 | -0.68 | -4.95 | 1.17 | 0.35 |
| 2017 | 0.02 | 1.33 | 0.52 | 2.38 | -2.29 | 1.33 | 0.52 |
| 2018 | -0.14 | 1.49 | 0.68 | -0.02 | -4.14 | 1.49 | 0.68 |
| 2019 | -0.17 | -0.52 | -1.38 | -1.81 | -5.61 | -0.52 | -1.38 |
| 2020 | -0.11 | -0.58 | -1.14 | 0.64 | -2.17 | -0.58 | -1.14 |
| 2021 | -0.15 | 0.55 | -0.07 | -0.97 | -4.13 | 0.55 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: 19% of the gross P&L (14% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.37% against 0.39%).
- Against the market: long side 0.14% a year (Sharpe 0.14), short side 0.28% (Sharpe 0.29; positive = its names lagged the market); long share 34%. Raw: long 7.99%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | -0.10% | -0.13 | 0.32 |
| mid | 76% | 0.30% | 0.39 | 0.34 |
| high | 50% | 0.20% | 0.28 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.061% | 15.6% | 2271 |
| APPY@2007-08-28 | RIOT | -0.054% | -13.6% | 411 |
| AGIO@2013-07-24 | AGIO | 0.051% | 12.9% | 1854 |
| MARA@2014-07-28 | MARA | 0.041% | 10.4% | 237 |
| SEDG@2015-03-26 | SEDG | 0.040% | 10.2% | 1435 |
| BLNK@2018-02-14 | BLNK | -0.039% | -10.0% | 322 |
| APA@2004-01-02 | APA | -0.038% | -9.5% | 2496 |
| NVAX@2004-01-02 | NVAX | 0.036% | 9.1% | 943 |
| STRP@2013-08-01 |  | 0.036% | 9.1% | 551 |
| PTC@2004-01-02 | PAR | 0.034% | 8.7% | 428 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00310 | 87.3% | 0.2710% | 6.9% |  |
| 2013-06-04 | ET@2012-03-22 | ET | -0.00443 | 52.4% | -0.2324% | -5.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00151 | 134.8% | 0.2036% | 5.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00130 | 145.0% | -0.1886% | -4.8% |  |
| 2021-02-08 | APPY@2007-08-28 | RIOT | -0.00431 | 40.2% | -0.1733% | -4.4% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00356 | -48.4% | 0.1723% | 4.4% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | 0.00403 | 42.4% | 0.1707% | 4.3% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00261 | 61.9% | 0.1617% | 4.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00089 | 172.2% | -0.1530% | -3.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00098 | 151.2% | 0.1485% | 3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: 222% of the gross P&L (13% of the absolute contributions); top 10 names: 60%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.28% against 0.21%).
- Against the market: long side -0.63% a year (Sharpe -0.40), short side 0.84% (Sharpe 0.51; positive = its names lagged the market); long share -304%. Raw: long 7.24%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -53% | -0.11% | -0.16 | 0.32 |
| mid | 68% | 0.14% | 0.21 | 0.34 |
| high | 85% | 0.17% | 0.29 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.035% | 17.1% | 551 |
| HP@2004-01-02 | HP | 0.032% | 15.5% | 2517 |
| PLT@2004-01-02 | POLY | 0.030% | 14.7% | 2517 |
| CRC@2014-12-01 | CRC | 0.030% | 14.4% | 929 |
| TRGP@2010-12-07 | TRGP | -0.029% | -14.0% | 2517 |
| BLNK@2018-02-14 | BLNK | -0.028% | -13.7% | 322 |
| CYH@2004-01-02 | CYH | 0.027% | 13.4% | 1671 |
| PTCT@2013-06-20 | PTCT | 0.027% | 13.3% | 1812 |
| APA@2004-01-02 | APA | -0.027% | -13.2% | 2482 |
| DVAX@2004-02-19 | DVAX | 0.026% | 12.7% | 959 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00141 | 193.5% | -0.2729% | -13.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00114 | 230.9% | -0.2643% | -12.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00068 | 295.4% | -0.2008% | -9.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00123 | 120.1% | -0.1471% | -7.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00092 | 151.2% | 0.1393% | 6.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00078 | 172.2% | -0.1350% | -6.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00127 | 96.0% | -0.1217% | -5.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00127 | 95.2% | -0.1206% | -5.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00102 | 112.4% | 0.1151% | 5.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00078 | 134.8% | 0.1056% | 5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.02 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **52,166**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
