# r2_sh14_rally_shorted_divergence__z

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (21, 126), z transform (do the tails carry it?).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.35 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.48 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1% / 15% / 12% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 1.02 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 49% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / 0.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.37 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.34 | 0.34 |
| residual Sharpe after momentum and reversal | 0.35 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.37 |
| rank IC x 100 | 0.07 | 0.04 |
| IC t-stat | 1.02 | 0.59 |
| P&L t-stat, gross, unsmoothed | 1.07 | 1.08 |
| Sharpe, gross, best-net half-life | 0.44 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.45 | **0.35** | 0.03 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.34 | 0.22 | 0.03 | 0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.15 | 0.02 | 0.01 | -0.03 | 0.11 | 0.05 | -0.12 | -0.11 | 0.14 | -0.01 | 0.00 | -0.01 | 0.02 | 0.05 | 0.12 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.67 | 0.34 | -4.01% | 4.27% | 33.9% |
| 2 | -1.38 | 0.20 | -2.01% | 2.05% | 16.3% |
| 5 | -0.93 | 0.26 | -1.30% | 1.41% | 11.2% |
| 10 | -0.64 | 0.33 | -0.84% | 1.03% | 8.1% |
| 20 | -0.36 | 0.41 | -0.46% | 0.74% | 5.9% |
| 40 | -0.18 | 0.45 | -0.23% | 0.56% | 4.5% |
| 60 | -0.12 | 0.44 | -0.16% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.06 | 0.11 | 0.12 | 0.11 | 0.10 | 0.09 | 0.09 | 0.12 | 0.13 | 0.16 | 0.15 | 0.21 | 0.19 | 0.18 | 0.15 | 0.13 | 0.15 | 0.15 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 0.46 | -0.28 | 0.56 | -3.02 | 0.66 | -0.01 |
| 2013 | 0.26 | 0.18 | -0.59 | 1.61 | -2.31 | -0.16 | -0.84 |
| 2014 | 0.23 | 1.51 | 0.72 | 1.07 | -2.68 | 1.15 | 0.46 |
| 2015 | 0.17 | -0.55 | -1.22 | 1.48 | -1.99 | -0.67 | -1.27 |
| 2016 | 0.10 | 0.87 | 0.17 | -1.02 | -4.09 | 1.33 | 0.68 |
| 2017 | -0.13 | 0.89 | 0.15 | 0.91 | -2.79 | 1.37 | 0.71 |
| 2018 | -0.01 | 2.56 | 1.83 | 1.81 | -1.36 | 2.41 | 1.75 |
| 2019 | 0.00 | -0.29 | -1.02 | -1.21 | -4.09 | -0.39 | -1.09 |
| 2020 | -0.15 | -1.08 | -1.51 | -0.43 | -2.53 | -1.13 | -1.51 |
| 2021 | 0.40 | 1.37 | 0.83 | 0.01 | -2.39 | 1.37 | 0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.45

- Top 1% of name-days: -1% of the gross P&L (15% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.60% against 0.58%).
- Against the market: long side 0.03% a year (Sharpe 0.02), short side 0.58% (Sharpe 0.45; positive = its names lagged the market); long share 5%. Raw: long 7.87%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.06% | -0.08 | 0.31 |
| mid | 56% | 0.33% | 0.40 | 0.34 |
| high | 55% | 0.32% | 0.42 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APHA@2018-11-02 |  | -0.041% | -7.1% | 115 |
| AGIO@2013-07-24 | AGIO | 0.041% | 7.0% | 1854 |
| ACAD@2004-05-27 | ACAD | -0.039% | -6.7% | 2231 |
| IPOA@2017-09-29 | SPCE | -0.038% | -6.5% | 531 |
| CPE@2004-01-02 | CPE | 0.037% | 6.4% | 1398 |
| X@2004-01-02 | X | 0.037% | 6.3% | 2517 |
| ESPR@2013-06-26 | ESPR | -0.036% | -6.2% | 1748 |
| SEDG@2015-03-26 | SEDG | 0.036% | 6.1% | 1435 |
| SA@2004-04-20 | SA | 0.035% | 6.1% | 2378 |
| IMMU@2004-01-02 |  | 0.035% | 6.0% | 912 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.00558 | -35.8% | 0.1998% | 3.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00194 | 98.0% | 0.1902% | 3.3% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00282 | 64.4% | -0.1814% | -3.1% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00354 | -48.4% | 0.1713% | 2.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00085 | 193.5% | -0.1651% | -2.8% |  |
| 2013-06-04 | ET@2012-03-22 | ET | -0.00311 | 52.4% | -0.1629% | -2.8% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | 0.00365 | 42.4% | 0.1550% | 2.7% |  |
| 2021-02-16 | APHA@2018-11-02 | APHA | -0.00536 | 28.3% | -0.1516% | -2.6% |  |
| 2021-02-09 | APHA@2018-11-02 | APHA | -0.00593 | 25.1% | -0.1491% | -2.6% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | 0.00516 | 28.7% | 0.1480% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: 37% of the gross P&L (19% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.63% against 0.51%).
- Against the market: long side -0.52% a year (Sharpe -0.24), short side 1.04% (Sharpe 0.48; positive = its names lagged the market); long share -99%. Raw: long 7.35%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -48% | -0.25% | -0.26 | 0.31 |
| mid | 84% | 0.43% | 0.48 | 0.34 |
| high | 64% | 0.32% | 0.37 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AERI@2013-10-25 | AERI | 0.048% | 9.4% | 1709 |
| ACAD@2004-05-27 | ACAD | -0.048% | -9.4% | 2231 |
| NVAX@2004-01-02 | NVAX | 0.046% | 9.0% | 929 |
| ITCI@2014-01-31 | ITCI | -0.045% | -8.8% | 1581 |
| PLT@2004-01-02 | POLY | 0.043% | 8.5% | 2517 |
| PZZA@2004-01-02 | PZZA | -0.042% | -8.3% | 2517 |
| ATRA@2014-10-16 | ATRA | 0.040% | 7.9% | 1560 |
| OMER@2009-10-08 | OMER | -0.040% | -7.8% | 1728 |
| CWEI@2004-01-02 |  | -0.038% | -7.4% | 1309 |
| SGMO@2004-01-02 | SGMO | -0.038% | -7.4% | 1862 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00340 | 193.5% | -0.6586% | -12.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00242 | 134.8% | 0.3269% | 6.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00257 | 120.1% | -0.3083% | -6.1% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00327 | 74.3% | -0.2427% | -4.8% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00302 | -75.9% | 0.2290% | 4.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00282 | 81.1% | 0.2286% | 4.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00234 | 95.2% | -0.2225% | -4.4% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00309 | 71.6% | 0.2212% | 4.3% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00332 | 64.4% | -0.2134% | -4.2% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | -0.00399 | 50.9% | -0.2033% | -4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.09 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **51,956**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
