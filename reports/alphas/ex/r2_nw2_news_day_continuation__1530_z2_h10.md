# r2_nw2_news_day_continuation__1530_z2_h10

[1530] as __1530 with |z1530[t]| >= 2 and H = 10.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.68 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.54 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 149% / 42% / 68% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.39 |
| IC t-stat (Newey-West, 10 lags) | -1.19 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.39 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -2.56 |
| annual return, net of 5 bps | 0.91% |
| daily turnover | 26.8% |
| cost-model cost a year | 27.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.81% / 5.30% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.42 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.44 | 0.34 |
| residual Sharpe after momentum and reversal | 0.68 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.47 |
| rank IC x 100 | -0.06 | 0.01 |
| IC t-stat | -1.19 | 0.28 |
| P&L t-stat, gross, unsmoothed | 1.39 | 1.09 |
| Sharpe, gross, best-net half-life | 0.51 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.07 |
| best-net half-life | 2 | 2 |
| style R² | 0.06 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.51 | **0.68** | 0.03 | -0.48 | 0.04 |
| unsmoothed (h0) | 0.44 | 0.60 | 0.04 | -0.59 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.07 | 0.02 | 0.01 | -0.02 | -0.03 | 0.01 | 0.23 | -0.04 | 0.01 | -0.02 | -0.03 | -0.01 | -0.02 | -0.01 | 0.06 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.44 | -1.66% | 6.41% | 50.8% |
| 2 | 0.10 | 0.51 | 0.91% | 3.38% | 26.8% |
| 5 | -0.07 | 0.27 | -0.49% | 2.13% | 16.9% |
| 10 | -0.54 | -0.23 | -2.74% | 1.34% | 10.7% |
| 20 | -0.61 | -0.34 | -2.55% | 0.89% | 7.0% |
| 40 | -0.48 | -0.23 | -1.62% | 0.61% | 4.8% |
| 60 | -0.43 | -0.18 | -1.36% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.01 | -0.01 | -0.05 | -0.02 | -0.05 | -0.02 | -0.05 | -0.06 | 0.02 | -0.03 | -0.02 | -0.04 | -0.04 | -0.04 | -0.05 | -0.05 | -0.05 | -0.07 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -0.15 | -0.63 | -0.35 | -0.98 | -0.15 | -0.63 |
| 2013 | 0.20 | 1.17 | 0.48 | 2.34 | 1.49 | 1.17 | 0.48 |
| 2014 | -0.43 | -1.30 | -1.96 | -1.36 | -2.25 | -1.30 | -1.96 |
| 2015 | -0.19 | -0.27 | -0.82 | -0.51 | -1.19 | -0.27 | -0.82 |
| 2016 | -0.18 | -0.61 | -1.02 | -0.57 | -1.12 | -0.61 | -1.02 |
| 2017 | 0.05 | 1.61 | 1.20 | 2.19 | 1.62 | 1.61 | 1.20 |
| 2018 | -0.14 | -0.91 | -1.38 | -1.14 | -1.85 | -0.91 | -1.38 |
| 2019 | 0.12 | 1.80 | 1.47 | 1.93 | 1.35 | 1.80 | 1.47 |
| 2020 | 0.28 | 1.19 | 0.93 | 1.06 | 0.72 | 1.19 | 0.93 |
| 2021 | 0.09 | 1.42 | 1.14 | 0.91 | 0.46 | 1.42 | 1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.51

- Top 1% of name-days: 149% of the gross P&L (42% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 4.41% against 4.52%).
- Against the market: long side -0.81% a year (Sharpe -0.12), short side 5.30% (Sharpe 0.76; positive = its names lagged the market); long share -18%. Raw: long 4.77%, short -0.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 2.23% | 0.45 | 0.23 |
| mid | 71% | 3.19% | 0.48 | 0.33 |
| high | -20% | -0.90% | -0.21 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 1.169% | 25.9% | 150 |
| CCXI@2012-02-08 | CCXI | 0.589% | 13.0% | 143 |
| VVUS@2004-01-02 | VVUS | -0.576% | -12.8% | 405 |
| KPTI@2013-11-06 | KPTI | 0.469% | 10.4% | 963 |
| CLVS@2011-11-16 | CLVS | 0.413% | 9.1% | 1028 |
| PTCT@2013-06-20 | PTCT | 0.405% | 9.0% | 812 |
| HAQ.U@2005-07-29 | ALT | -0.395% | -8.7% | 87 |
| INSM@2004-01-02 | INSM | 0.337% | 7.5% | 490 |
| ICPT@2012-10-11 | ICPT | 0.333% | 7.4% | 677 |
| CVM@2004-01-02 | CVM | 0.325% | 7.2% | 62 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.09869 | -61.9% | 6.1137% | 13.6% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.08990 | 57.0% | 5.1239% | 11.4% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.05954 | 77.5% | -4.6167% | -10.2% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.09442 | -38.1% | -3.5926% | -8.0% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.06965 | 45.5% | 3.1721% | 7.0% |  |
| 2016-02-26 | PTCT@2013-06-20 | PTCT | -0.09535 | -29.4% | 2.8050% | 6.2% |  |
| 2016-03-01 | PTCT@2013-06-20 | PTCT | -0.08251 | -30.5% | 2.5125% | 5.6% |  |
| 2020-02-10 | ENR@2004-01-02 | EPC | 0.08783 | 27.5% | 2.4177% | 5.4% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | -0.07300 | -32.3% | 2.3612% | 5.2% |  |
| 2021-07-19 | CYTK@2004-04-29 | CYTK | 0.05529 | 40.4% | 2.2340% | 5.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: 76% of the gross P&L (15% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 5.70% against 4.95%).
- Against the market: long side -1.73% a year (Sharpe -0.21), short side 6.63% (Sharpe 0.74; positive = its names lagged the market); long share -35%. Raw: long 2.27%, short 2.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 2.21% | 0.35 | 0.22 |
| mid | 63% | 3.13% | 0.39 | 0.29 |
| high | -8% | -0.38% | -0.07 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.618% | 12.5% | 44 |
| CCXI@2012-02-08 | CCXI | 0.572% | 11.6% | 18 |
| RVNC@2014-02-06 | RVNC | -0.553% | -11.2% | 93 |
| RDUS@2014-06-06 | RDUS | 0.545% | 11.0% | 64 |
| PBYI@2012-10-19 | PBYI | 0.544% | 11.0% | 170 |
| CVM@2004-01-02 | CVM | 0.520% | 10.5% | 19 |
| CLVS@2011-11-16 | CLVS | 0.482% | 9.7% | 136 |
| MNTA@2004-06-22 | MNTA | -0.478% | -9.7% | 101 |
| ACAD@2004-05-27 | ACAD | -0.475% | -9.6% | 150 |
| ESPR@2013-06-26 | ESPR | -0.452% | -9.1% | 89 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.08062 | 77.5% | -6.2512% | -12.6% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.09869 | -61.9% | 6.1137% | 12.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.05027 | 99.8% | -5.0164% | -10.1% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.06371 | 72.0% | 4.5885% | 9.3% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | -0.12847 | 35.7% | -4.5814% | -9.3% |  |
| 2016-02-26 | PTCT@2013-06-20 | PTCT | -0.13833 | -29.4% | 4.0691% | 8.2% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | -0.12324 | -32.3% | 3.9863% | 8.1% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.10249 | -38.1% | -3.8999% | -7.9% |  |
| 2016-09-06 | DVAX@2004-02-19 | DVAX | -0.13699 | 28.3% | -3.8800% | -7.8% |  |
| 2021-02-23 | EBIX@2004-01-02 | EBIX | -0.13969 | -23.9% | 3.3435% | 6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.03 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **24,530**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
